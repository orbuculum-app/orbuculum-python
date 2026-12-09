# Rule

BE-452: a standing instruction stored as data with a scope. Its state (status, version in force, precedence) changes; its versions never do. `current` is the content of version `version`; for an active rule, the version in force.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | BE-452: a workspace rule — a standing instruction stored as data, with its version in force | 
**var_class** | **str** | workspace: changed only with full access; personal: visible to and changed by its owner only | 
**owner_user_id** | **int** | Owner of a personal rule; null for a workspace rule | 
**status** | **str** |  | 
**version** | **int** | Number of the latest version; for an active rule, the version in force | 
**prevailed_by_rule_id** | **int** | For a rule retired by a precedence choice, the rule that prevailed over it | 
**created_at** | **datetime** |  | 
**updated_at** | **datetime** |  | 
**current** | [**RuleVersion**](RuleVersion.md) |  | 
**conflict** | **List[int]** | POST /api/rule/select only (BE-456): ids of the visible active rules of the other class (the caller&#39;s personal rule against a workspace rule, or the reverse) with the same scope and type and a different action, ascending; empty when there is none. Both rules are returned and each names the other: no rule wins, the agent asks the user which applies. Absent from the other operations. | [optional] 

## Example

```python
from orbuculum_client.models.rule import Rule

# TODO update the JSON string below
json = "{}"
# create an instance of Rule from a JSON string
rule_instance = Rule.from_json(json)
# print the JSON string representation of the object
print(Rule.to_json())

# convert the object into a dict
rule_dict = rule_instance.to_dict()
# create an instance of Rule from a dict
rule_from_dict = Rule.from_dict(rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


