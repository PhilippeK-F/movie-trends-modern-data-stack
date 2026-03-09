
  create view "warehouse"."public"."gold_genre_kpis__dbt_tmp"
    
    
  as (
    select
  trim(unnest(string_to_array(coalesce(genres,''), ','))) as genre,
  count(*) as movies_count,
  avg(vote_average) as avg_rating,
  avg(runtime) as avg_runtime,
  sum(vote_count) as total_votes
from "warehouse"."public"."silver_movies"
where genres is not null and genres <> ''
group by 1
order by movies_count desc
  );