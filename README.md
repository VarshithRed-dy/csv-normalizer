# CSV Normalization & Processing Service

A FastAPI-based service for cleaning, validating, and normalizing large CSV datasets.

## Features

- **CSV Upload & Processing**: Upload CSV files and automatically clean/normalize them
- **Column Normalization**: Converts column names to lowercase with underscores
- **Data Cleaning**: Removes duplicates and handles missing values
- **Data Validation**: Validates datasets for quality issues
- **Logging**: Comprehensive logging with loguru
- **Benchmarking**: Built-in performance testing tools
- **RESTful API**: Easy-to-use FastAPI endpoints

## Project Structure

```
csv-normalizer/
├── app/                    # Main application
│   ├── main.py            # FastAPI app entry point
│   ├── routes.py          # API endpoints
│   ├── processor.py       # CSV processing functions
│   ├── validator.py       # Data validation
│   └── logger.py          # Logging configuration
├── benchmark/             # Performance testing
│   ├── benchmark_processing.py   # Timing benchmarks
│   └── generate_large_csv.py     # Test data generation
├── data/                  # Data storage
│   ├── raw/              # Input CSV files
│   └── processed/        # Output CSV files
├── tests/                # Unit tests
│   └── test_processor.py
├── logs/                 # Application logs
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

View API documentation at `http://127.0.0.1:8000/docs`

## API Endpoints

### Upload and Process CSV

**POST** `/upload`

Upload a CSV file for processing.

**Request**: Multipart form with file

**Response**:
```json
{
  "rows": 832,
  "columns": 3,
  "errors": [],
  "output_file": "data/processed/processed_creditcard.csv"
}
```

## Usage Examples

### Via API (curl)

```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@data/raw/creditcard.csv"
```

### Via Python

```python
from app.processor import process_csv

df = process_csv("data/raw/creditcard.csv")
print(df.head())
```

## Running Tests

```bash
pytest tests/
```

For verbose output:

```bash
pytest tests/ -v
```

## Performance Benchmarking

### Generate Large Test Dataset

```bash
python -m benchmark.generate_large_csv
```

This creates a 1 million row CSV file for testing.

### Run Benchmark

```bash
python -m benchmark.benchmark_processing
```

Output example:
```
Load time: 0.18 seconds
Normalize time: 0.001 seconds
Clean time: 0.27 seconds
Rows processed: 832
Columns: 3
Processing time (seconds): 0.45
```

## Data Processing Pipeline

1. **Load CSV**: Read CSV file using pandas
2. **Normalize Columns**: 
   - Strip whitespace
   - Convert to lowercase
   - Replace spaces with underscores
3. **Clean Data**:
   - Replace missing value tokens (NA, N/A, null, empty strings) with NaN
   - Remove duplicate rows
4. **Validate**: Check for data quality issues

## Logging

Application logs are stored in `logs/app.log` with the following format:

```
2026-01-22 13:17:53.593 | INFO | app.processor:load_csv:8 - Loading CSV file: ...
```

## Development

### Project Dependencies

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Loguru**: Advanced logging
- **Pytest**: Testing framework

### Adding New Features

1. Create functions in `app/processor.py` or `app/validator.py`
2. Add routes in `app/routes.py`
3. Write tests in `tests/test_processor.py`
4. Run tests before committing

## License

MIT License
