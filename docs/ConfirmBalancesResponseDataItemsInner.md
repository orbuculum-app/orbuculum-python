# ConfirmBalancesResponseDataItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **int** | The row&#39;s account_id | 
**status** | **str** | confirmed: the balances are equal and the account is marked. balance_changed: they differ, nothing is written. not_available: the account does not exist, is not visible to the role or its balance is hidden for it (one answer for all three), nothing is written. forbidden: visible, but a system account or one the role may not manage, nothing is written. | 
**balance** | **str** | The account&#39;s current balance at the currency&#39;s precision, the number that was compared (&#39;0.00&#39;-form when the account has no transactions); null for not_available | 
**balance_confirmed_at** | **str** | The account&#39;s confirmation after this request (UTC, Y-m-d H:i:s): the new one for confirmed, the unchanged previous one (or null) otherwise; null for not_available | 

## Example

```python
from orbuculum_client.models.confirm_balances_response_data_items_inner import ConfirmBalancesResponseDataItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmBalancesResponseDataItemsInner from a JSON string
confirm_balances_response_data_items_inner_instance = ConfirmBalancesResponseDataItemsInner.from_json(json)
# print the JSON string representation of the object
print(ConfirmBalancesResponseDataItemsInner.to_json())

# convert the object into a dict
confirm_balances_response_data_items_inner_dict = confirm_balances_response_data_items_inner_instance.to_dict()
# create an instance of ConfirmBalancesResponseDataItemsInner from a dict
confirm_balances_response_data_items_inner_from_dict = ConfirmBalancesResponseDataItemsInner.from_dict(confirm_balances_response_data_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


