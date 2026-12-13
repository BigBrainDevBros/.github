#!/usr/bin/env ruby
# Validate the pilot workflows and screen a Git diff without printing credential values.

require "open3"
require "optparse"
require "yaml"

PROVIDER_PATTERNS = {
  "GitHub token" => /\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{60,255})\b/,
  "AWS access key ID" => /\b(?:AKIA|ASIA)[A-Z0-9]{16}\b/,
  "Stripe live key" => /\b(?:sk|rk)_live_[A-Za-z0-9]{16,}\b/,
  "Supabase secret key" => /\bsb_secret_[A-Za-z0-9_-]{16,}\b/,
  "Private key header" => /-----BEGIN (?:[A-Z0-9]+ )?(?:PRIVATE KEY|PGP PRIVATE KEY BLOCK)-----/
}.freeze

options = {}
OptionParser.new do |parser|
  parser.banner = "Usage: ruby check-pilot.rb [--base REF] [REPOSITORY]"
  parser.on("--base REF", "Screen changes from the merge base with HEAD") { |ref| options[:base] = ref }
end.parse!
abort "Expected at most one repository path." if ARGV.length > 1

repo = File.expand_path(ARGV.first || ".")
workflows = Dir.glob(File.join(repo, ".github/workflows/*.{yml,yaml}")).sort
abort "No workflows found under .github/workflows." if workflows.empty?

errors = []
workflows.each do |file|
  path = File.basename(file)
  workflow = YAML.safe_load_file(file)
  permissions = workflow.fetch("permissions", nil)
  events = workflow.fetch("on") { workflow.fetch(true, {}) }
  triggers = events.is_a?(Hash) ? events.keys : Array(events)
  if !permissions.is_a?(Hash) || permissions.values.any? { |value| value == "write" }
    errors << "#{path}: declare a read-only workflow permission map."
  end
  errors << "#{path}: review pull_request_target separately from the pilot." if triggers.include?("pull_request_target")

  workflow.fetch("jobs", {}).each do |name, job|
    grants = job.fetch("permissions", permissions)
    writable = grants == "write-all" || (grants.is_a?(Hash) && grants.value?("write"))
    if writable && triggers.include?("pull_request")
      errors << "#{path}/#{name}: pull-request jobs must have read-only permissions."
    end
    ([job] + job.fetch("steps", [])).each do |step|
      uses = step.fetch("uses", "")
      next if uses.empty? || uses.start_with?("./")

      action, ref = uses.split("@", 2)
      if action == "actions/checkout"
        persisted = step.fetch("with", {}).fetch("persist-credentials", nil)
        if persisted != false && !(writable && persisted == true && !triggers.include?("pull_request"))
          errors << "#{path}/#{name}: disable checkout credential persistence or explicitly require it for a write job."
        end
      end
      if writable && !action.start_with?("actions/", "github/") && !ref.to_s.match?(/\A[0-9a-f]{40}\z/i)
        errors << "#{path}/#{name}: pin third-party actions in write jobs to full commit SHAs."
      end
    end
  end
rescue Psych::Exception, TypeError, NoMethodError, ArgumentError
  errors << "#{path}: unable to read the workflow structure."
end

git = ["git", "-C", repo]
diff = ["diff", "--no-ext-diff", "--no-textconv", "--unified=0"]
if options[:base]
  base, status = Open3.capture2(*git, "rev-parse", "--verify", "--end-of-options", options[:base] + "^{commit}")
  abort "Unable to resolve the requested base." unless status.success?
  diff << "#{base.strip}...HEAD"
else
  diff << "--cached"
end
patch, status = Open3.capture2(*git, *diff, "--")
abort "Unable to read repository changes." unless status.success?

patch.b.each_line.with_index(1) do |line, number|
  next unless line.start_with?("+") && !line.start_with?("+++ ")

  PROVIDER_PATTERNS.each do |label, pattern|
    next unless line.match?(pattern)

    errors << "Diff line #{number}: possible #{label}; review locally."
  end
end

abort errors.join("\n") unless errors.empty?
puts "Pilot workflow and changed-line security checks passed."
