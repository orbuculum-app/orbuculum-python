# RetireRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**id** | **int** |  | 

## Example

```python
from orbuculum_client.models.retire_rule_request import RetireRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RetireRuleRequest from a JSON string
retire_rule_request_instance = RetireRuleRequest.from_json(json)
# print the JSON string representation of the object
print(RetireRuleRequest.to_json())

# convert the object into a dict
retire_rule_request_dict = retire_rule_request_instance.to_dict()
# create an instance of RetireRuleRequest from a dict
retire_rule_request_from_dict = RetireRuleRequest.from_dict(retire_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


