# Ethereum Data Analytics: Security, Compliance, and Authenticity

This repository contains the methodology and implementation for the Ethereum Data Analytics Bounty.

## Methodology

### 1. Security
We analyze transaction patterns to detect phishing, malware, and unauthorized draining of wallets. 
- **Dusting Attacks**: Identified by tracking high-frequency, low-value transactions.
- **Rapid Draining**: Detected by measuring the velocity of fund outflows from compromised wallets.

### 2. Compliance
Our compliance module focuses on AML (Anti-Money Laundering) and sanctions screening.
- **Sanctions Screening**: Cross-referencing transaction participants against OFAC and other global watchlists.
- **Mixer Detection**: Identifying addresses that aggregate funds from numerous sources and forward them.

### 3. Authenticity
We verify the authenticity of digital assets to protect users from scams.
- **Copycat NFTs**: Using string similarity to flag collections mimicking established projects.
- **Honeypot Tokens**: Analyzing DEX trade data to find tokens that allow buying but restrict selling.

## Setup & Execution

1. Install dependencies: `pip install pandas numpy requests`
2. Place your datasets (CSV format) in the `data/` directory.
3. Run the analytics script: `python analytics/security_compliance_authenticity.py`

## Data Sources
- Dune Analytics
- Etherscan API
- OFAC Sanctions List