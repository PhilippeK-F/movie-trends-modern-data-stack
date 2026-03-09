with src as (
  select * from {{ source('warehouse', 'bronze_movies') }}
)
select
  movie_id,
  title,
  release_date,
  release_year,
  original_language,
  popularity,
  vote_average,
  vote_count,
  runtime,
  revenue,
  budget,
  genres
from src
where movie_id is not null