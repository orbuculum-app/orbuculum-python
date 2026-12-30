# ConfirmBalancesResponse

One outcome per request row, in request order

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** | HTTP status code | [optional] 
**data** | [**ConfirmBalancesResponseData**](ConfirmBalancesResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.confirm_balances_response import ConfirmBalancesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmBalancesResponse from a JSON string
confirm_balances_response_instance = ConfirmBalancesResponse.from_json(json)
# print the JSON string representation of the object
print(ConfirmBalancesResponse.to_json())

# convert the object into a dict
confirm_balances_response_dict = confirm_balances_response_instance.to_dict()
# create an instance of ConfirmBalancesResponse from a dict
confirm_balances_response_from_dict = ConfirmBalancesResponse.from_dict(confirm_balances_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


