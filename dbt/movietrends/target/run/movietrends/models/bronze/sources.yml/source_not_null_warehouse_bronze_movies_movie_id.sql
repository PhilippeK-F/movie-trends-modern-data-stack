
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select movie_id
from "warehouse"."public"."bronze_movies"
where movie_id is null



  
  
      
    ) dbt_internal_test