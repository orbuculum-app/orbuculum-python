# ConfirmRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**id** | **int** |  | 
**prevails** | **str** | Which side prevails over a conflicting active rule | [optional] 

## Example

```python
from orbuculum_client.models.confirm_rule_request import ConfirmRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ConfirmRuleRequest from a JSON string
confirm_rule_request_instance = ConfirmRuleRequest.from_json(json)
# print the JSON string representation of the object
print(ConfirmRuleRequest.to_json())

# convert the object into a dict
confirm_rule_request_dict = confirm_rule_request_instance.to_dict()
# create an instance of ConfirmRuleRequest from a dict
confirm_rule_request_from_dict = ConfirmRuleRequest.from_dict(confirm_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


