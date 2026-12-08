# UpdateRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**id** | **int** |  | 
**verbatim** | **str** | The owner&#39;s wording, stored byte-exact; must contain a non-space character | 
**structured** | [**RuleStructured**](RuleStructured.md) |  | 
**source_message_id** | **str** | Id of the message the edit came from | [optional] 
**prevails** | **str** | On an active rule: \&quot;this\&quot; retires the conflicting active rules; absent refuses a conflict | [optional] 

## Example

```python
from orbuculum_client.models.update_rule_request import UpdateRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateRuleRequest from a JSON string
update_rule_request_instance = UpdateRuleRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateRuleRequest.to_json())

# convert the object into a dict
update_rule_request_dict = update_rule_request_instance.to_dict()
# create an instance of UpdateRuleRequest from a dict
update_rule_request_from_dict = UpdateRuleRequest.from_dict(update_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


