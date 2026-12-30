# ConfirmBalancesRequestItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **int** |  | 
**balance** | **str** | The balance the person saw: a decimal string in the account&#39;s currency (not a JSON number), compared with the current balance at the currency&#39;s precision | 

## Example

```python
from orbuculum_client.models.confirm_balances_request_items_inner import ConfirmBalancesRequestItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmBalancesRequestItemsInner from a JSON string
confirm_balances_request_items_inner_instance = ConfirmBalancesRequestItemsInner.from_json(json)
# print the JSON string representation of the object
print(ConfirmBalancesRequestItemsInner.to_json())

# convert the object into a dict
confirm_balances_request_items_inner_dict = confirm_balances_request_items_inner_instance.to_dict()
# create an instance of ConfirmBalancesRequestItemsInner from a dict
confirm_balances_request_items_inner_from_dict = ConfirmBalancesRequestItemsInner.from_dict(confirm_balances_request_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


