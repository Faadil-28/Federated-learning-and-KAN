$banks = @("A", "B", "C", "D", "E")
$baseDir = "d:\Projects\Federated Banking System Complete"
$outDir = "$baseDir\Client_Nodes"

New-Item -ItemType Directory -Force -Path $outDir | Out-Null

foreach ($bank in $banks) {
    $nodeDir = "$outDir\Bank${bank}_Node"
    New-Item -ItemType Directory -Force -Path "$nodeDir\federated" | Out-Null
    New-Item -ItemType Directory -Force -Path "$nodeDir\ml" | Out-Null
    New-Item -ItemType Directory -Force -Path "$nodeDir\data" | Out-Null
    New-Item -ItemType Directory -Force -Path "$nodeDir\models" | Out-Null
    New-Item -ItemType Directory -Force -Path "$nodeDir\configs" | Out-Null

    Copy-Item "$baseDir\federated\__init__.py" "$nodeDir\federated\" -Force
    Copy-Item "$baseDir\federated\flower_client.py" "$nodeDir\federated\" -Force
    Copy-Item "$baseDir\ml\__init__.py" "$nodeDir\ml\" -Force
    Copy-Item "$baseDir\ml\mlp.py" "$nodeDir\ml\" -Force
    Copy-Item "$baseDir\data\feature_names.json" "$nodeDir\data\" -Force
    Copy-Item "$baseDir\data\Bank${bank}_data.csv" "$nodeDir\data\" -Force
    Copy-Item "$baseDir\models\Bank${bank}_scaler.pkl" "$nodeDir\models\" -Force
    Copy-Item "$baseDir\models\Bank${bank}_mlp_local.pt" "$nodeDir\models\" -Force
    
    if (Test-Path "$baseDir\models\Bank${bank}_kan_local.pt") {
        Copy-Item "$baseDir\models\Bank${bank}_kan_local.pt" "$nodeDir\models\" -Force
    }

    Copy-Item "$baseDir\configs\model_config.json" "$nodeDir\configs\" -Force
    Copy-Item "$baseDir\requirements.txt" "$nodeDir\" -Force
}
Write-Output "Created client nodes in $outDir"
