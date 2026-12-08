# SelectRules200ResponseDataConflictsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule_id** | **int** |  | [optional] 
**conflicting_rule_id** | **int** |  | [optional] 

## Example

```python
from orbuculum_client.models.select_rules200_response_data_conflicts_inner import SelectRules200ResponseDataConflictsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SelectRules200ResponseDataConflictsInner from a JSON string
select_rules200_response_data_conflicts_inner_instance = SelectRules200ResponseDataConflictsInner.from_json(json)
# print the JSON string representation of the object
print(SelectRules200ResponseDataConflictsInner.to_json())

# convert the object into a dict
select_rules200_response_data_conflicts_inner_dict = select_rules200_response_data_conflicts_inner_instance.to_dict()
# create an instance of SelectRules200ResponseDataConflictsInner from a dict
select_rules200_response_data_conflicts_inner_from_dict = SelectRules200ResponseDataConflictsInner.from_dict(select_rules200_response_data_conflicts_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


