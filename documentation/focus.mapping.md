# FinOpsFlow - FOCUS Column Mapping

## Project
Cloud Cost Intelligence & Unit Economics Engine

## Objective
Map AWS and Azure mock billing data into a common
FOCUS-style structure.

## 1. AWS Mapping

| AWS Source Column | FOCUS Column | Mapping |
|---|---|---|
| lineItem/ProductCode | ServiceName | Direct |
| lineItem/UnblendedCost | BilledCost | Training approximation |
| product/region | RegionName | Direct |
| Not available | BillingCurrency | Missing in source |
| Not available | ChargePeriodStart | Missing in source |
| Not available | ChargePeriodEnd | Missing in source |
| Derived | ServiceProviderName | AWS |
| Derived | ServiceCategory | To be classified |

## 2. Azure Mapping

| Azure Source Column | FOCUS Column | Mapping |
|---|---|---|
| meterCategory | ServiceName | Training mapping |
| pretaxCost | BilledCost | Training approximation |
| currency | BillingCurrency | Direct |
| date | ChargePeriodStart | Date only |
| resourceLocation | RegionName | Direct |
| resourceName | ResourceName | Direct |
| Derived | ServiceProviderName | Azure |
| Derived | ServiceCategory | To be classified |
| Not available | ChargePeriodEnd | Missing in source |

## 3. Important Notes

1. AWS and Azure datasets are synthetic mock data.
2. AWS currency is not included as a source column.
3. AWS billing date is not included.
4. Azure date contains date information only.
5. BilledCost mappings are training approximations,
   not verified invoice-equivalent amounts.
6. EffectiveCost is not calculated yet.
7. Missing fields must be handled transparently.

## 4. Expected Common Columns

- ServiceProviderName
- ServiceName
- ServiceCategory
- BilledCost
- BillingCurrency
- ChargePeriodStart
- ChargePeriodEnd
- RegionName
- ResourceName

## Result

FOCUS column mapping analysis completed.

Next step: AWS and Azure FOCUS standardization.