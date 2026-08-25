"""
Ethereum Data Analytics Methodology
Focus: Security, Compliance, and Authenticity
"""
import pandas as pd
import numpy as np

def load_dataset(path):
    return pd.read_csv(path)

def analyze_security(df):
    dusting = df[(df['value_eth'] < 0.001) & (df['tx_count'] > 50)]
    draining = df.groupby('from_address').agg(
        total_out=('value_eth', 'sum'),
        tx_count=('hash', 'count'),
        time_span=('timestamp', lambda x: x.max() - x.min())
    )
    high_velocity = draining[(draining['total_out'] > 10) & (draining['time_span'] < 3600)]
    return {
        'dusting_addresses': dusting['from_address'].unique().tolist(),
        'rapid_draining_addresses': high_velocity.index.tolist()
    }

def analyze_compliance(df, sanctioned_addresses):
    sanctioned_interactions = df[df['to_address'].isin(sanctioned_addresses) | df['from_address'].isin(sanctioned_addresses)]
    mixer_candidates = df.groupby('to_address').agg(
        unique_sources=('from_address', 'nunique'),
        total_volume=('value_eth', 'sum')
    )
    mixers = mixer_candidates[(mixer_candidates['unique_sources'] > 50) & (mixer_candidates['total_volume'] > 100)]
    return {
        'sanctioned_interactions_count': len(sanctioned_interactions),
        'mixer_candidate_addresses': mixers.index.tolist()
    }

def analyze_authenticity(nft_transfers_df, known_collections):
    copycats = []
    for _, row in nft_transfers_df.iterrows():
        for known in known_collections:
            if known in row['collection_name'] and row['collection_name'] != known:
                copycats.append(row['contract_address'])
    honeypot_candidates = nft_transfers_df[nft_transfers_df['sell_tx_count'] == 0]
    return {
        'copycat_contracts': list(set(copycats)),
        'potential_honeypots': honeypot_candidates['contract_address'].unique().tolist()
    }

if __name__ == '__main__':
    print('Ethereum Analytics Methodology')