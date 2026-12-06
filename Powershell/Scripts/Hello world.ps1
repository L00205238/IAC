$MyModulePath = "$env:USERPROFILE\Documents\PowerShell\Modules\HelloWorld"

$MyModule = @'
# HelloWorld.PSM1
Function Get-HelloWorld {
    "Hello World from JOR"
}
'@

New-Item -Path $MyModulePath -ItemType Directory -Force | Out-Null
$MyModule | Out-File -FilePath "$MyModulePath\HelloWorld.PSM1" -Encoding UTF8
Import-Module -Name "$MyModulePath\HelloWorld.PSM1" -Force
Get-Module -Name HelloWorld
Get-HelloWorld