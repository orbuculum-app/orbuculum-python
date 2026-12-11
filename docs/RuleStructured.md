# RuleStructured

BE-452: the machine-readable part of a rule version. The scope's keys are copied into the version's scope columns; selection and conflicts read them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | free rule type; no fixed catalogue; rules conflict only within one type | 
**scope** | [**RuleStructuredScope**](RuleStructuredScope.md) |  | 
**action** | **Dict[str, object]** | what the rule does; any non-empty object. The optional key done (boolean) is the posting state a write the rule matches must have (false &#x3D; not posted); without it the rule says nothing about posting. | 

## Example

```python
from orbuculum_client.models.rule_structured import RuleStructured

# TODO update the JSON string below
json = "{}"
# create an instance of RuleStructured from a JSON string
rule_structured_instance = RuleStructured.from_json(json)
# print the JSON string representation of the object
print(RuleStructured.to_json())

# convert the object into a dict
rule_structured_dict = rule_structured_instance.to_dict()
# create an instance of RuleStructured from a dict
rule_structured_from_dict = RuleStructured.from_dict(rule_structured_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


