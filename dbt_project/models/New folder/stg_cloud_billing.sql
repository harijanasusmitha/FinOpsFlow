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
FROM {{ source('finops', 'unified_focus') }}