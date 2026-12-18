# Open-Meteo Weather Pipeline

This pipeline fetches current weather data using the Open-Meteo API and performs validation and normalization of the received data.

## Getting Started

### Prerequisites
Ensure you have the following installed:
- Python 3.x
- Dagster

### Setup
1. Clone the repository.
2. Install the required packages:
   ```bash
   pip install dagster dagster-graphql requests
   ```
3. To run the pipeline, set your latitude and longitude in the execution configuration.

### Configuration
The pipeline requires configuration for latitude and longitude:
```yaml
latitude: {latitude_here}
longitude: {longitude_here}
```

### Outputs
The pipeline will output:
- Current temperature
- Precipitation
- Wind speed
- Timestamp

For more information on API usage, visit the [Open-Meteo documentation](https://api.open-meteo.com/v1/forecast).

---