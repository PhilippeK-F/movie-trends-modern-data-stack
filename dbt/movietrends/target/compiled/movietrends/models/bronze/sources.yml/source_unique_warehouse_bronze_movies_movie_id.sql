
    
    

select
    movie_id as unique_field,
    count(*) as n_records

from "warehouse"."public"."bronze_movies"
where movie_id is not null
group by movie_id
having count(*) > 1


