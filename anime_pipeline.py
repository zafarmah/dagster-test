from dagster import op, job, Definitions, AssetMaterialization, ScheduleDefinition
import requests

# Asset to fetch anime data from an API
@op
def fetch_anime_data() -> list:
    """
    Fetch anime data from a public API and handle potential errors.
    """
    try:
        response = requests.get("https://api.anime.com/anime")  # Example API endpoint
        response.raise_for_status()  # Raise an error for bad responses
        anime_data = response.json()  # Parse the JSON response

        if anime_data is None:
            raise ValueError("No data returned from API")
        
        # Validate data before materializing
        yield AssetMaterialization.asset_key("anime_data", metadata={"count": len(anime_data)})
        return anime_data
    except Exception as e:
        raise RuntimeError(f"An error occurred while fetching anime data: {e}")

# Asset to clean the anime data
@op
def clean_anime_data(anime_data: list) -> list:
    """
    Clean the data, removing duplicates and unwanted entries.
    """
    cleaned_data = list({anime['id']: anime for anime in anime_data}.values())  # Remove duplicates by anime ID
    # Validate data before materializing
    yield AssetMaterialization.asset_key("cleaned_data", metadata={"count": len(cleaned_data)})
    return cleaned_data

# Asset to aggregate the anime data
@op
def aggregate_anime_data(cleaned_data: list) -> dict:
    """
    Aggregate data based on ratings or genres.
    """
    if not cleaned_data:
        return {"total": 0, "average_rating": 0}  # Safeguard against empty data
    
    aggregated_data = {
        "total": len(cleaned_data),
        "average_rating": sum(anime['rating'] for anime in cleaned_data) / len(cleaned_data)
        # Add more aggregation criteria as necessary
    }
    yield AssetMaterialization.asset_key("aggregated_data", metadata={"count": aggregated_data["total"]})
    return aggregated_data

# Job definition involving all assets
@job
def create_anime_pipeline():
    try:
        aggregated_data = aggregate_anime_data(clean_anime_data(fetch_anime_data()))
    except Exception as e:
        raise RuntimeError(f"An error occurred in the pipeline execution: {e}")

# Schedule for the job to run periodically
create_anime_schedule = ScheduleDefinition(job=create_anime_pipeline, cron_schedule="0 0 * * *")  # Daily at midnight

# Register assets, jobs, and schedules
defs = Definitions(
    assets=[fetch_anime_data, clean_anime_data, aggregate_anime_data],
    jobs=[create_anime_pipeline],
    schedules=[create_anime_schedule]
)