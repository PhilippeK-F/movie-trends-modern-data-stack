
  create view "warehouse"."public"."gold_year_kpis__dbt_tmp"
    
    
  as (
    select
  release_year,
  count(*) as movies_count,
  avg(vote_average) as avg_rating,
  avg(popularity) as avg_popularity
from "warehouse"."public"."silver_movies"
where release_year is not null
group by 1
order by release_year
  );