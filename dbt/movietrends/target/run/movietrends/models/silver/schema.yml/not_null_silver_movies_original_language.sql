
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select original_language
from "warehouse"."public"."silver_movies"
where original_language is null



  
  
      
    ) dbt_internal_test