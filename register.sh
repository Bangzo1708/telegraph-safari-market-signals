#!/usr/bin/env bash
# Register safari-market-signals on Ethereum Sepolia testnet.
# Requires: MINER_PRIVATE_KEY (testnet-only key) funded with a little Sepolia
# ETH for gas. Test USDC bond is minted for free below. No real funds.
set -euo pipefail
export PATH="$HOME/.foundry/bin:$PATH"
DIAMOND=0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b
RPC=https://ethereum-sepolia-rpc.publicnode.com
USDC=0xcc194e1a843B658526D0D5C431f670028582Ae17
YAML_URL=https://raw.githubusercontent.com/Bangzo1708/telegraph-safari-market-signals/main/miner.yaml
FEE_ADDRESS=0xE0D94ee35CF3c080D66B1CfA95e06707DC2ffCd5
MIN_PRICE=10000
INTENTS='["STOCK_PRICE_ASX_EQUITY","STOCK_PRICE_US_EQUITY","FX_NOW_EUR","FX_NOW_CAD","FX_NOW_SEK","CURRENCY_EXCHANGE_CONVERT","WEATHER_CHECK_TEMPERATURE","CVE_LOOKUP_CVSS"]'
ME=$(cast wallet address --private-key "$MINER_PRIVATE_KEY")
YAML_HASH="0x$(curl -s "$YAML_URL" | sha256sum | awk '{print $1}')"
echo "miner wallet: $ME"
echo "yaml: $YAML_URL"
echo "yaml sha256: $YAML_HASH"
cast call "$DIAMOND" "quoteMinerBond(uint256)(uint256,uint256)" 8 --rpc-url "$RPC"
cast send "$USDC" "mint(address,uint256)" "$ME" 10000000 --rpc-url "$RPC" --private-key "$MINER_PRIVATE_KEY"
cast send "$USDC" "approve(address,uint256)" "$DIAMOND" 5000000 --rpc-url "$RPC" --private-key "$MINER_PRIVATE_KEY"
echo "dry run:"
cast call "$DIAMOND" "registerMiner(string,bytes32,address,uint256,string[])(uint256)" "$YAML_URL" "$YAML_HASH" "$FEE_ADDRESS" "$MIN_PRICE" "$INTENTS" --from "$ME" --rpc-url "$RPC"
cast send "$DIAMOND" "registerMiner(string,bytes32,address,uint256,string[])" "$YAML_URL" "$YAML_HASH" "$FEE_ADDRESS" "$MIN_PRICE" "$INTENTS" --rpc-url "$RPC" --private-key "$MINER_PRIVATE_KEY"
