
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select genre
from "warehouse"."public"."gold_genre_kpis"
where genre is null



  
  
      
    ) dbt_internal_test