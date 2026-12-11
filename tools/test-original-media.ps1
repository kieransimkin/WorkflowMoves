$ErrorActionPreference='Stop'
$tokens=$null;$errors=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'wordpress_blog_api.ps1'),[ref]$tokens,[ref]$errors)
if($errors.Count){throw 'Syntax errors'}
$fn=$ast.Find({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -eq 'Get-OriginalMediaUrl'},$true)
Invoke-Expression $fn.Extent.Text
$normal=[pscustomobject]@{source_url='https://example.org/uploads/cover.jpg'}
if((Get-OriginalMediaUrl $normal) -ne $normal.source_url){throw 'Non-scaled route changed'}
$scaled=[pscustomobject]@{source_url='https://example.org/uploads/cover-scaled.jpg';media_details=[pscustomobject]@{original_image='cover.jpg'}}
if((Get-OriginalMediaUrl $scaled) -ne 'https://example.org/uploads/cover.jpg'){throw 'Original image route incorrect'}
foreach($unsafe in @('../cover.jpg','https://other.example/cover.jpg','..','sub/cover.jpg')){
 $scaled.media_details.original_image=$unsafe;$rejected=$false
 try{$null=Get-OriginalMediaUrl $scaled}catch{$rejected=$true}
 if(-not $rejected){throw 'Unsafe original image path accepted'}
}
'PASS: original/source URL distinction; non-scaled compatibility; unsafe original-image paths rejected. No network or mutation.'
