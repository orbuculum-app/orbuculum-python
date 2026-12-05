# WorkspaceContextModalDefaultsTabsCustom

BE-447. Where the Custom tab places the context account (BE-414) and which counterparty it fills: the side it holds in its newest record of any type in the Custom scope when it fits both Custom sides, otherwise the one side its class allows (sender first); the counterparty is that record's other outer end (for a double: the outer end on the context account's free side), never a hidden account. Computed whatever the caller's add mode is.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**side** | **str** |  | 
**counterparty_id** | **int** |  | 

## Example

```python
from orbuculum_client.models.workspace_context_modal_defaults_tabs_custom import WorkspaceContextModalDefaultsTabsCustom

# TODO update the JSON string below
json = "{}"
# create an instance of WorkspaceContextModalDefaultsTabsCustom from a JSON string
workspace_context_modal_defaults_tabs_custom_instance = WorkspaceContextModalDefaultsTabsCustom.from_json(json)
# print the JSON string representation of the object
print(WorkspaceContextModalDefaultsTabsCustom.to_json())

# convert the object into a dict
workspace_context_modal_defaults_tabs_custom_dict = workspace_context_modal_defaults_tabs_custom_instance.to_dict()
# create an instance of WorkspaceContextModalDefaultsTabsCustom from a dict
workspace_context_modal_defaults_tabs_custom_from_dict = WorkspaceContextModalDefaultsTabsCustom.from_dict(workspace_context_modal_defaults_tabs_custom_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


