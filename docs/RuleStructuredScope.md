# RuleStructuredScope

an absent key means any; {} is the whole workspace

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **int** |  | [optional] 
**counterparty_id** | **int** |  | [optional] 
**label_id** | **int** |  | [optional] 
**operation_type** | **str** |  | [optional] 

## Example

```python
from orbuculum_client.models.rule_structured_scope import RuleStructuredScope

# TODO update the JSON string below
json = "{}"
# create an instance of RuleStructuredScope from a JSON string
rule_structured_scope_instance = RuleStructuredScope.from_json(json)
# print the JSON string representation of the object
print(RuleStructuredScope.to_json())

# convert the object into a dict
rule_structured_scope_dict = rule_structured_scope_instance.to_dict()
# create an instance of RuleStructuredScope from a dict
rule_structured_scope_from_dict = RuleStructuredScope.from_dict(rule_structured_scope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


