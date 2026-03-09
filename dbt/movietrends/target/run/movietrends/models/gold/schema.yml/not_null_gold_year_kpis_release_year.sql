
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select release_year
from "warehouse"."public"."gold_year_kpis"
where release_year is null



  
  
      
    ) dbt_internal_test