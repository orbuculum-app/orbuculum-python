# ConfirmBalancesRequest

Balances a person saw, one row per account, to confirm against the current balances

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**items** | [**List[ConfirmBalancesRequestItemsInner]**](ConfirmBalancesRequestItemsInner.md) | 1 to 200 rows, each account at most once. Extra keys in a row are ignored. | 

## Example

```python
from orbuculum_client.models.confirm_balances_request import ConfirmBalancesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmBalancesRequest from a JSON string
confirm_balances_request_instance = ConfirmBalancesRequest.from_json(json)
# print the JSON string representation of the object
print(ConfirmBalancesRequest.to_json())

# convert the object into a dict
confirm_balances_request_dict = confirm_balances_request_instance.to_dict()
# create an instance of ConfirmBalancesRequest from a dict
confirm_balances_request_from_dict = ConfirmBalancesRequest.from_dict(confirm_balances_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


