from dagster import op, job, Definitions, AssetMaterialization, ScheduleDefinition

# Asset to fetch anime data from an API
@op
def fetch_anime_data():
    # Fetch anime data from a data source/API
    # Assume we get data in JSON format
    anime_data = ...  # replace with data fetching logic
    yield AssetMaterialization.asset_key("anime_data", metadata={"count": len(anime_data)})
    return anime_data

# Asset to clean the anime data
@op
def clean_anime_data(anime_data):
    # Clean the data, remove duplicates, etc.
    cleaned_data = ...  # replace with cleaning logic
    yield AssetMaterialization.asset_key("cleaned_data", metadata={"count": len(cleaned_data)})
    return cleaned_data

# Asset to aggregate the anime data
@op
def aggregate_anime_data(cleaned_data):
    # Aggregate data, e.g., based on anime ratings or genres
    aggregated_data = ...  # replace with aggregation logic
    yield AssetMaterialization.asset_key("aggregated_data", metadata={"count": len(aggregated_data)})
    return aggregated_data

# Job definition involving all assets
@job
def create_anime_pipeline():
    aggregated_data = aggregate_anime_data(clean_anime_data(fetch_anime_data()))

# Schedule for the job to run periodically
create_anime_schedule = ScheduleDefinition(job=create_anime_pipeline, cron_schedule="0 0 * * *")  # Daily at midnight

# Register assets, jobs, and schedules
defs = Definitions(
    assets=[fetch_anime_data, clean_anime_data, aggregate_anime_data],
    jobs=[create_anime_pipeline],
    schedules=[create_anime_schedule]
)