<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-prd-product-requirements-doc.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-prd-product-requirements-doc'
)

$ErrorActionPreference = 'Stop'
$SkillId = '251'
$SkillSlug = 'pmg-prd-product-requirements-doc'
$RepoUrl = 'https://github.com/vbc-official/pmg-prd-product-requirements-doc.git'

$RequiredInputs = @(
    @{ Field = 'Problem Statement & Evidence'; Detail = 'User pain point supported by qualitative interview quotes, support ticket volume, or funnel drop-off data.' },
    @{ Field = 'Target Persona & Use Case'; Detail = 'Primary user segment, workflow context, and frequency of the job being solved.' },
    @{ Field = 'Business Goal & Success Metrics'; Detail = 'Target primary KPI (e.g., activation rate, task completion time) plus counter-metrics to prevent regressions.' },
    @{ Field = 'Constraints & Dependencies'; Detail = 'Timeline targets, compliance/security boundaries, platform limitations, and upstream/downstream team dependencies.' }
)
$Checklist = @(
    'Decision-ready PRD markdown document with Executive Summary, Goals, Non-Goals, and P0/P1 requirements.',
    'Telemetry tracking plan listing event names, triggers, and success/guardrail metric formulas.',
    'Edge-case and failure-state matrix covering permissions, empty states, and offline or timeout behavior.',
    'Sign-off table recording Engineering, Design, and QA reviewers with resolved open questions.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Sharp, Decision-Ready Product Requirements Documents (PRDs)'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
