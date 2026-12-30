# ConfirmBalancesResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[ConfirmBalancesResponseDataItemsInner]**](ConfirmBalancesResponseDataItemsInner.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.confirm_balances_response_data import ConfirmBalancesResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmBalancesResponseData from a JSON string
confirm_balances_response_data_instance = ConfirmBalancesResponseData.from_json(json)
# print the JSON string representation of the object
print(ConfirmBalancesResponseData.to_json())

# convert the object into a dict
confirm_balances_response_data_dict = confirm_balances_response_data_instance.to_dict()
# create an instance of ConfirmBalancesResponseData from a dict
confirm_balances_response_data_from_dict = ConfirmBalancesResponseData.from_dict(confirm_balances_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


