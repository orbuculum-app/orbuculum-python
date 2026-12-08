# RememberRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**var_class** | **str** |  | 
**verbatim** | **str** | The owner&#39;s wording, stored byte-exact; must contain a non-space character | 
**structured** | [**RuleStructured**](RuleStructured.md) |  | 
**source_message_id** | **str** | Id of the message the rule came from | [optional] 

## Example

```python
from orbuculum_client.models.remember_rule_request import RememberRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RememberRuleRequest from a JSON string
remember_rule_request_instance = RememberRuleRequest.from_json(json)
# print the JSON string representation of the object
print(RememberRuleRequest.to_json())

# convert the object into a dict
remember_rule_request_dict = remember_rule_request_instance.to_dict()
# create an instance of RememberRuleRequest from a dict
remember_rule_request_from_dict = RememberRuleRequest.from_dict(remember_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


