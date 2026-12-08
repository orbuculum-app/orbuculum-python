# RuleVersion

BE-452: one immutable version of a rule: the owner's wording, the structured part and its source. Versions are never changed; an edit or a rollback adds a new one.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** | BE-452: one immutable version of a rule | 
**verbatim** | **str** | the owner&#39;s wording, byte-exact | 
**structured** | [**RuleStructured**](RuleStructured.md) |  | 
**source_message_id** | **str** | Id of the message the version came from; null when none was sent | 
**source_user_id** | **int** | User who wrote this version | 
**source_channel** | **str** | ui, api, mcp, chatbot, import or bot | 
**source_client** | **str** | Attested MCP client label; null outside MCP | 
**created_at** | **datetime** |  | 

## Example

```python
from orbuculum_client.models.rule_version import RuleVersion

# TODO update the JSON string below
json = "{}"
# create an instance of RuleVersion from a JSON string
rule_version_instance = RuleVersion.from_json(json)
# print the JSON string representation of the object
print(RuleVersion.to_json())

# convert the object into a dict
rule_version_dict = rule_version_instance.to_dict()
# create an instance of RuleVersion from a dict
rule_version_from_dict = RuleVersion.from_dict(rule_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


