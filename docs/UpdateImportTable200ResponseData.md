# UpdateImportTable200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transactions** | [**List[ImportStagedRow]**](ImportStagedRow.md) | Staged rows of the requested chunk, newest date first. | [optional] 
**chunks** | **object** |  | [optional] 

## Example

```python
from orbuculum_client.models.update_import_table200_response_data import UpdateImportTable200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateImportTable200ResponseData from a JSON string
update_import_table200_response_data_instance = UpdateImportTable200ResponseData.from_json(json)
# print the JSON string representation of the object
print(UpdateImportTable200ResponseData.to_json())

# convert the object into a dict
update_import_table200_response_data_dict = update_import_table200_response_data_instance.to_dict()
# create an instance of UpdateImportTable200ResponseData from a dict
update_import_table200_response_data_from_dict = UpdateImportTable200ResponseData.from_dict(update_import_table200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


