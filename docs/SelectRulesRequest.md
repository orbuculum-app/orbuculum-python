# SelectRulesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**account_ids** | **List[int]** | Accounts named in the turn or draft posting | [optional] 
**counterparty_ids** | **List[int]** | Counterparties named in the turn or draft posting | [optional] 
**label_ids** | **List[int]** | Labels named in the turn or draft posting | [optional] 
**operation_types** | **List[str]** | Operation types named in the turn or draft posting | [optional] 

## Example

```python
from orbuculum_client.models.select_rules_request import SelectRulesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SelectRulesRequest from a JSON string
select_rules_request_instance = SelectRulesRequest.from_json(json)
# print the JSON string representation of the object
print(SelectRulesRequest.to_json())

# convert the object into a dict
select_rules_request_dict = select_rules_request_instance.to_dict()
# create an instance of SelectRulesRequest from a dict
select_rules_request_from_dict = SelectRulesRequest.from_dict(select_rules_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


