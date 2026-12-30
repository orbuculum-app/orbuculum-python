# BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**currency** | **str** |  | 
**currency_code** | **str** | ISO code of the account currency (&#39;&#39; when absent) | 
**type** | **str** | Account type slug; the int id is type_id | 
**type_id** | **int** | Account type id (int); null &#x3D; P&amp;L account | 
**kind** | **str** | Account kind code, as Account.kind: debt, asset, or null &#x3D; not stated. The list may grow: treat an unknown code as null. | 

## Example

```python
from orbuculum_client.models.balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account import BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount

# TODO update the JSON string below
json = "{}"
# create an instance of BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount from a JSON string
balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account_instance = BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount.from_json(json)
# print the JSON string representation of the object
print(BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount.to_json())

# convert the object into a dict
balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account_dict = balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account_instance.to_dict()
# create an instance of BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount from a dict
balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account_from_dict = BalancesReportResponseDataPeriodsInnerCreditCategoriesInnerAccountsInnerAccount.from_dict(balances_report_response_data_periods_inner_credit_categories_inner_accounts_inner_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


