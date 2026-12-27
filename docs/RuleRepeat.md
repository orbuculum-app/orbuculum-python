# RuleRepeat

The caller set the same field to the same value on two or more records that share an attribute: an account on the side the edits left unchanged, or the record's comment (compared without case and outer or repeated spaces). Only the caller's own edits made in the web interface or through the bot count; edits by any other client, changes of done, created records, edits in an undone change set and undo edits do not. Not returned when a later edit of the same attribute and field set another value, when the caller accepted or declined this attribute, field and value, when fewer than two records the caller may view still hold the value, or when one active rule visible to the caller already sets it on all of them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribute_kind** | **str** | What the records share: an account (account_id) or a comment (comment) | 
**account_id** | **int** | The shared account when attribute_kind is account; null otherwise | 
**comment** | **str** | The shared comment, normalised (lower case, outer spaces trimmed, inner runs of white space as one space), when attribute_kind is comment; null otherwise | 
**var_field** | **str** | The corrected field, named as a rule action key | 
**value** | **int** | The common value after the edits: an account id for the account fields, a label id or null for label_id | 
**transaction_ids** | **List[int]** | The records that still hold the value and that the caller may view, ascending; at least two | 

## Example

```python
from orbuculum_client.models.rule_repeat import RuleRepeat

# TODO update the JSON string below
json = "{}"
# create an instance of RuleRepeat from a JSON string
rule_repeat_instance = RuleRepeat.from_json(json)
# print the JSON string representation of the object
print(RuleRepeat.to_json())

# convert the object into a dict
rule_repeat_dict = rule_repeat_instance.to_dict()
# create an instance of RuleRepeat from a dict
rule_repeat_from_dict = RuleRepeat.from_dict(rule_repeat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


