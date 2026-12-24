<#
    Remove-DeepAbi-UnusedImages-2.ps1
    ---------------------------------------------------------------------------
    Deletes image files left unreferenced by the service-page image
    replacements. Every file below was verified unreferenced by:

      * no literal assets/images/... path in any generated .html, .css, .js
        or manifest (174 referenced paths were enumerated and all resolve),
      * no quoted image-name argument in any page builder under scripts/pages
        or in scripts/build_site.py, with comments stripped so commented-out
        names do not count as live references,
      * a full render of all 20 pages at 1440px and 390px with these files
        actually removed: 0 broken images, 0 HTTP 4xx, 0 horizontal overflow,
        and all 183 <picture> elements still had every <source> and the <img>
        fallback present.

    Nothing under C:\Users\deepa\Documents\Codex is touched: the approved
    source images and ZIP packages there are the masters and stay put.

    Each file is copied to a timestamped backup folder OUTSIDE the project and
    the copy is verified by SHA-256 before the original is deleted. Any
    mismatch aborts the run.

    Usage:
        .\Remove-DeepAbi-UnusedImages-2.ps1 -WhatIf     # preview, deletes nothing
        .\Remove-DeepAbi-UnusedImages-2.ps1             # perform the deletion
#>

[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$ProjectRoot = 'I:\My Drive\work-station\DeepAbi-Innovations\DeepAbi',
    [string]$BackupRoot  = "$env:USERPROFILE\DeepAbi-image-cleanup-backups"
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

# --- sanity: refuse to run anywhere that is not the project ------------------
if (-not (Test-Path -LiteralPath (Join-Path $ProjectRoot 'index.html'))) {
    throw "index.html not found under '$ProjectRoot'. Refusing to run: this does not look like the DeepAbi project."
}
if (-not (Test-Path -LiteralPath (Join-Path $ProjectRoot 'assets\images\services'))) {
    throw "assets\images\services not found under '$ProjectRoot'. Refusing to run."
}

# =============================================================================
# GROUP 1 - hyphenated service-card duplicates (24 files)
#   Superseded when the eight service cards moved to lowercase-underscore
#   names. Same artwork, larger files. Nothing references them.
# =============================================================================
$group1 = @(
    'assets\images\services\avif\ai-automation.avif'
    'assets\images\services\avif\application-development.avif'
    'assets\images\services\avif\cloud-maintenance.avif'
    'assets\images\services\avif\complete-it-services.avif'
    'assets\images\services\avif\custom-business-software.avif'
    'assets\images\services\avif\integration-modernisation.avif'
    'assets\images\services\avif\saas-product-development.avif'
    'assets\images\services\avif\website-development.avif'
    'assets\images\services\webp\ai-automation.webp'
    'assets\images\services\webp\application-development.webp'
    'assets\images\services\webp\cloud-maintenance.webp'
    'assets\images\services\webp\complete-it-services.webp'
    'assets\images\services\webp\custom-business-software.webp'
    'assets\images\services\webp\integration-modernisation.webp'
    'assets\images\services\webp\saas-product-development.webp'
    'assets\images\services\webp\website-development.webp'
    'assets\images\services\jpg\ai-automation.jpg'
    'assets\images\services\jpg\application-development.jpg'
    'assets\images\services\jpg\cloud-maintenance.jpg'
    'assets\images\services\jpg\complete-it-services.jpg'
    'assets\images\services\jpg\custom-business-software.jpg'
    'assets\images\services\jpg\integration-modernisation.jpg'
    'assets\images\services\jpg\saas-product-development.jpg'
    'assets\images\services\jpg\website-development.jpg'
)

# =============================================================================
# GROUP 2 - artwork replaced during the image-accuracy work (13 files)
#   landing_page             - its screen carries a "trusted by" strip of real
#                              trademarks (Google, Microsoft, airbnb, HubSpot,
#                              Slack); dropped from use and now unreferenced.
#   corporate_website_design - invented figures (128,430 users, 92% uptime...).
#   landing_page_development - the invented "Growvance" brand.
#   website-development-workspace - the old Website Development hero, replaced
#                              by wd_responsive_web_design. Its only remaining
#                              mention was the dead "image" field in
#                              service_data.py, which has been removed.
# =============================================================================
$group2 = @(
    'assets\images\services\avif\landing_page.avif'
    'assets\images\services\webp\landing_page.webp'
    'assets\images\services\jpg\landing_page.jpg'
    'assets\images\projects\avif\corporate_website_design.avif'
    'assets\images\projects\webp\corporate_website_design.webp'
    'assets\images\projects\jpg\corporate_website_design.jpg'
    'assets\images\projects\avif\landing_page_development.avif'
    'assets\images\projects\webp\landing_page_development.webp'
    'assets\images\projects\jpg\landing_page_development.jpg'
    'assets\images\services\avif\website-development-workspace.avif'
    'assets\images\services\webp\website-development-workspace.webp'
    'assets\images\services\jpg\website-development-workspace.jpg'
    'assets\images\services\png\website-development-workspace.png'
)

# =============================================================================
# GROUP 3 - mis-named copies produced by the ZIP extractions (3 files)
#   custom_business-software.webp      mixed separator; the correct file is
#                                      custom_business_software.webp
#   deepabi_services_art_transparent   underscore copy of the hyphenated
#                                      Services hero art that the pages use
#   website_development_workspace.webp underscore copy of a file being removed
#                                      in group 2 anyway
# =============================================================================
$group3 = @(
    'assets\images\services\webp\custom_business-software.webp'
    'assets\images\services\avif\deepabi_services_art_transparent.avif'
    'assets\images\services\webp\website_development_workspace.webp'
)

# =============================================================================
# GROUP 4 - stray ZIP extraction folders (24 files)
#   assets\images\services\website_development\ and
#   assets\images\services\custom_business_software\ are whole extra copies of
#   the service-card and process images that already live in the avif\ webp\
#   jpg\ folders the site actually loads from. No page reads these paths.
# =============================================================================
$group4 = @()
foreach ($n in @('ai_automation','application_development','cloud_maintenance',
                 'complete_it_services','custom_business_software',
                 'integration_modernisation','saas_product_development')) {
    $group4 += "assets\images\services\website_development\avif\$n.avif"
    $group4 += "assets\images\services\website_development\webp\$n.webp"
    $group4 += "assets\images\services\website_development\jpg\$n.jpg"
}
$group4 += 'assets\images\services\custom_business_software\avif\custom_business_software_process.avif'
$group4 += 'assets\images\services\custom_business_software\webp\custom_business_software_process.webp'
$group4 += 'assets\images\services\custom_business_software\jpg\custom_business_software_process.jpg'

$targets = @()
$targets += $group1; $targets += $group2; $targets += $group3; $targets += $group4

# Groups 1-3 have filenames that exist nowhere else in the project, so a bare
# filename match is meaningful for them. Group 4 does NOT: those nested copies
# share their filenames with the live files in services\avif|webp|jpg, so only
# a full-path match means anything there. Checking group 4 by filename would
# always "find" the live reference and the script could never run.
$nested = $group4

Write-Host ""
Write-Host "DeepAbi unused-image cleanup" -ForegroundColor Cyan
Write-Host "  project : $ProjectRoot"
Write-Host "  targets : $($targets.Count) files"
Write-Host ""

# =============================================================================
# SAFEGUARD - re-verify against the project as it stands RIGHT NOW.
#   Scans every .html .css .js .py .json .webmanifest .xml .txt outside
#   assets\ and .git\ for a reference to any target. Aborts before touching
#   anything if even one is found, so the script can never delete a file that
#   has been put back into use since it was written.
# =============================================================================
Write-Host "Safeguard: re-checking all $($targets.Count) targets against current project sources..." -ForegroundColor Cyan

$sourceFiles = Get-ChildItem -LiteralPath $ProjectRoot -Recurse -File -ErrorAction Stop |
    Where-Object {
        $_.Extension -in '.html','.css','.js','.py','.json','.webmanifest','.xml','.txt' -and
        $_.FullName -notlike "*$([IO.Path]::DirectorySeparatorChar)assets$([IO.Path]::DirectorySeparatorChar)*" -and
        $_.FullName -notlike "*$([IO.Path]::DirectorySeparatorChar).git$([IO.Path]::DirectorySeparatorChar)*"
    }

$sources = @{}
foreach ($sf in $sourceFiles) {
    $sources[$sf.FullName.Substring($ProjectRoot.Length).TrimStart('\','/')] = (Get-Content -LiteralPath $sf.FullName -Raw -ErrorAction SilentlyContinue)
}
Write-Host "  scanned $($sources.Count) source file(s)"

# names that the live site actually loads - used to tell a real reference from
# a filename shared with a file we are keeping
$liveNames = [System.Collections.Generic.HashSet[string]]::new()
foreach ($text in $sources.Values) {
    foreach ($m in [regex]::Matches($text, 'assets/images/[A-Za-z0-9_\-/]+\.(?:avif|webp|png|jpe?g)')) {
        [void]$liveNames.Add((Split-Path $m.Value -Leaf))
    }
}

$referenced = @()
foreach ($rel in $targets) {
    $fwd  = $rel -replace '\\','/'
    $leaf = Split-Path $rel -Leaf
    foreach ($kv in $sources.GetEnumerator()) {
        $text = $kv.Value
        if ($null -eq $text) { continue }
        if ($text.Contains($fwd) -or $text.Contains($rel)) {
            $referenced += [pscustomobject]@{ Target = $rel; In = $kv.Key; How = 'full path' }
            break
        }
        if (($nested -notcontains $rel) -and (-not $liveNames.Contains($leaf)) -and $text.Contains($leaf)) {
            $referenced += [pscustomobject]@{ Target = $rel; In = $kv.Key; How = 'filename' }
            break
        }
    }
}

if ($referenced.Count -gt 0) {
    Write-Host ""
    Write-Host "ABORT: $($referenced.Count) target(s) are referenced by the project as it stands now." -ForegroundColor Red
    foreach ($r in $referenced) {
        Write-Host ("   {0}`n      <- {1}  ({2})" -f $r.Target, $r.In, $r.How) -ForegroundColor Red
    }
    Write-Host ""
    throw "Deletion refused: the target list is out of date. Nothing was changed."
}
Write-Host "  OK - none of the $($targets.Count) targets is referenced. Proceeding." -ForegroundColor Green
Write-Host ""

# --- resolve and report, before touching anything ----------------------------
$present = @(); $absent = @(); $bytes = 0
foreach ($rel in $targets) {
    $full = Join-Path $ProjectRoot $rel
    if (Test-Path -LiteralPath $full -PathType Leaf) {
        $present += [pscustomobject]@{ Rel = $rel; Full = $full; Size = (Get-Item -LiteralPath $full).Length }
        $bytes += (Get-Item -LiteralPath $full).Length
    } else { $absent += $rel }
}

foreach ($f in $present) { "  DELETE  {0,8:N0} KB  {1}" -f ($f.Size / 1KB), $f.Rel | Write-Host }
if ($absent.Count) {
    Write-Host ""
    Write-Host "  Already gone (skipped), $($absent.Count):" -ForegroundColor DarkYellow
    foreach ($a in $absent) { Write-Host "    - $a" -ForegroundColor DarkYellow }
}
Write-Host ""
Write-Host ("  {0} file(s), {1:N2} MB to reclaim" -f $present.Count, ($bytes / 1MB)) -ForegroundColor Cyan
Write-Host ""

if ($WhatIfPreference) {
    Write-Host "-WhatIf: nothing was changed. Re-run without -WhatIf to delete." -ForegroundColor Yellow
    return
}
if ($present.Count -eq 0) { Write-Host "Nothing to do."; return }

# --- back up, verify by SHA-256, then delete ---------------------------------
$stamp     = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupDir = Join-Path $BackupRoot $stamp
New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
Write-Host "Backing up to: $backupDir" -ForegroundColor Cyan

$deleted = 0
foreach ($f in $present) {
    $dest = Join-Path $backupDir $f.Rel
    New-Item -ItemType Directory -Path (Split-Path $dest -Parent) -Force | Out-Null

    Copy-Item -LiteralPath $f.Full -Destination $dest -Force

    $srcHash = (Get-FileHash -LiteralPath $f.Full -Algorithm SHA256).Hash
    $bakHash = (Get-FileHash -LiteralPath $dest   -Algorithm SHA256).Hash
    if ($srcHash -ne $bakHash) {
        throw "ABORT: backup hash mismatch for '$($f.Rel)'. Original kept. Nothing further deleted."
    }

    if ($PSCmdlet.ShouldProcess($f.Rel, 'Delete')) {
        Remove-Item -LiteralPath $f.Full -Force
        $deleted++
    }
}

# --- drop the now-empty stray extraction folders -----------------------------
foreach ($d in @('assets\images\services\website_development',
                 'assets\images\services\custom_business_software')) {
    $full = Join-Path $ProjectRoot $d
    if (Test-Path -LiteralPath $full) {
        $left = Get-ChildItem -LiteralPath $full -Recurse -File -ErrorAction SilentlyContinue
        if (-not $left) {
            Remove-Item -LiteralPath $full -Recurse -Force
            Write-Host "  Removed empty folder: $d" -ForegroundColor DarkGray
        } else {
            Write-Host "  Kept $d - still contains $($left.Count) file(s)" -ForegroundColor Yellow
        }
    }
}

Write-Host ""
Write-Host ("Done. {0} file(s) deleted, {1:N2} MB reclaimed." -f $deleted, ($bytes / 1MB)) -ForegroundColor Green
Write-Host "Backup (SHA-256 verified): $backupDir" -ForegroundColor Green
Write-Host "Restore with:  Copy-Item -Path '$backupDir\*' -Destination '$ProjectRoot' -Recurse -Force"
Write-Host ""
