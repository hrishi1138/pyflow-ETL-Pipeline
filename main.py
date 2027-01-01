from pyflow.pipeline import run_pipeline

if __name__ == "__main__":
    row_written = run_pipeline('config/covid.yaml')
    print(f"Successfully loaded {row_written} rows !")