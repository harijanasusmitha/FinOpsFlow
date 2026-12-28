
  
  create view "finopsflow"."main"."stg_cloud_billing__dbt_tmp" as (
    SELECT
    ServiceProviderName,
    ServiceName,
    ServiceCategory,
    CAST(BilledCost AS DOUBLE) AS BilledCost,
    BillingCurrency,
    CAST(ChargePeriodStart AS DATE) AS ChargePeriodStart,
    CAST(ChargePeriodEnd AS DATE) AS ChargePeriodEnd,
    RegionName,
    ResourceName
FROM "finopsflow"."main"."unified_focus"
  );
