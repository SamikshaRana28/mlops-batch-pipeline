# import argparse
# import pandas as pd
# import numpy as np
# import yaml
# import logging
# import time
# import json
# import sys
# import os

# def setup_logger(log_file):
#     logging.basicConfig(
#         filename=log_file,
#         level=logging.INFO,
#         format='%(asctime)s - %(levelname)s - %(message)s'
#     )

# def write_error(output, version, message):
#     error_json = {
#         "version": version if version else "v1",
#         "status": "error",
#         "error_message": message
#     }
#     with open(output, "w") as f:
#         json.dump(error_json, f, indent=2)
#     print(json.dumps(error_json, indent=2))
#     sys.exit(1)

# def main():
#     parser = argparse.ArgumentParser()
#     parser.add_argument("--input", required=True)
#     parser.add_argument("--config", required=True)
#     parser.add_argument("--output", required=True)
#     parser.add_argument("--log-file", required=True)

#     args = parser.parse_args()

#     setup_logger(args.log_file)

#     start_time = time.time()
#     logging.info("Job started")

#     # ---- Load config ----
#     try:
#         with open(args.config) as f:
#             config = yaml.safe_load(f)

#         seed = config["seed"]
#         window = config["window"]
#         version = config["version"]

#         np.random.seed(seed)

#         logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

#     except Exception as e:
#         write_error(args.output, None, f"Config error: {str(e)}")

#     # ---- Load data ----
#     try:
#         if not os.path.exists(args.input):
#             raise Exception("Input file not found")

#         df = pd.read_csv(args.input, sep=",", engine="python", skiprows=0)

#         df.columns = df.columns.str.strip().str.lower()

        

#         if "close" not in df.columns:
#             df = pd.read_csv(args.input, sep=",", engine="python", skiprows=1)
#             df.columns = df.columns.str.strip().str.lower()

#         if df.empty:
#             raise Exception("CSV is empty")

#         if "close" not in df.columns:
#             raise Exception(f"Missing 'close' column. Found: {df.columns.tolist()}")

#         logging.info(f"Rows loaded: {len(df)}")

#     except Exception as e:
#         write_error(args.output, version, f"Data error: {str(e)}")

#     # ---- Processing ----
#     try:
#         logging.info("Calculating rolling mean")

#         df["rolling_mean"] = df["close"].rolling(window=window).mean()

#         df = df.dropna()

#         logging.info("Generating signal")

#         df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

#         rows_processed = len(df)
#         signal_rate = df["signal"].mean()

#         latency_ms = int((time.time() - start_time) * 1000)

#         result = {
#             "version": version,
#             "rows_processed": rows_processed,
#             "metric": "signal_rate",
#             "value": round(signal_rate, 4),
#             "latency_ms": latency_ms,
#             "seed": seed,
#             "status": "success"
#         }

#         with open(args.output, "w") as f:
#             json.dump(result, f, indent=2)

#         print(json.dumps(result, indent=2))

#         logging.info(f"Metrics: {result}")
#         logging.info("Job completed successfully")

#     except Exception as e:
#         write_error(args.output, version, f"Processing error: {str(e)}")

# if __name__ == "__main__":
#     main()














import argparse
import pandas as pd
import numpy as np
import yaml
import logging
import time
import json
import sys
import os

def setup_logger(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def write_error(output, version, message):
    error_json = {
        "version": version if version else "v1",
        "status": "error",
        "error_message": message
    }
    with open(output, "w") as f:
        json.dump(error_json, f, indent=2)
    print(json.dumps(error_json, indent=2))
    sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    setup_logger(args.log_file)

    start_time = time.time()
    logging.info("Job started")

    # ---- Load config ----
    try:
        with open(args.config) as f:
            config = yaml.safe_load(f)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

    except Exception as e:
        write_error(args.output, None, f"Config error: {str(e)}")

    # ---- Load data ----
    try:
        if not os.path.exists(args.input):
            raise Exception("Input file not found")

        df = pd.read_csv(args.input, sep=",", engine="python", skiprows=0)

        df.columns = df.columns.str.strip().str.lower()

        

        if "close" not in df.columns:
            df = pd.read_csv(args.input, sep=",", engine="python", skiprows=1)
            df.columns = df.columns.str.strip().str.lower()

        if df.empty:
            raise Exception("CSV is empty")

        if "close" not in df.columns:
            raise Exception(f"Missing 'close' column. Found: {df.columns.tolist()}")

        logging.info(f"Rows loaded: {len(df)}")

    except Exception as e:
        write_error(args.output, version, f"Data error: {str(e)}")

    # ---- Processing ----
    try:
        logging.info("Calculating rolling mean")

        df["rolling_mean"] = df["close"].rolling(window=window).mean()

        df = df.dropna()

        logging.info("Generating signal")

        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

        rows_processed = len(df)
        signal_rate = df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        result = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        with open(args.output, "w") as f:
            json.dump(result, f, indent=2)

        print(json.dumps(result, indent=2))

        logging.info(f"Metrics: {result}")
        logging.info("Job completed successfully")

    except Exception as e:
        write_error(args.output, version, f"Processing error: {str(e)}")

if __name__ == "__main__":
    main()