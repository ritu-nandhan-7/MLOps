import argparse
import pandas as pd
import numpy as np
import yaml
import time
import logging
import json
parser = argparse.ArgumentParser()

parser.add_argument('--input')
parser.add_argument('--config')
parser.add_argument('--output')
parser.add_argument('--log-file')
args = parser.parse_args()

logging.basicConfig(filename=args.log_file, level=logging.INFO)
logging.info("Job started")
start = time.time()
try:

    with open(args.config, 'r') as f:
        config = yaml.safe_load(f)

    seed = config['seed']
    window = config['window']
    version = config['version']

    np.random.seed(seed)

    logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

    df = pd.read_csv(args.input, header=None)
    df = df[0].str.split(',', expand=True)
    df.columns = df.iloc[0]
    df = df[1:]
    df.columns = df.columns.str.strip().str.lower()
    df = df.apply(pd.to_numeric, errors='coerce')
    if 'close' not in df.columns:
        raise Exception("Missing 'close' column")
    
    logging.info(f"Rows loaded: {len(df)}")
    
    df['rolling_mean'] = df['close'].rolling(window).mean()
    logging.info("Rolling mean computed")

    df['signal'] = (df['close'] > df['rolling_mean']).astype(int)
    logging.info("Signal generation completed")
    rows_processed = len(df)
    signal_rate = df['signal'].mean()

    latency_ms = int((time.time() - start) * 1000)


    output = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": float(signal_rate),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }

    with open(args.output, 'w') as f:
        json.dump(output, f, indent=2)

    print(output)
    logging.info("Job completed successfully")

except Exception as e:
    error_output = {
        "version": "v1",
        "status": "error",
        "error_message": str(e)
    }

    with open(args.output, 'w') as f:
        json.dump(error_output, f, indent=2)

    print(error_output)
    logging.error(str(e))
