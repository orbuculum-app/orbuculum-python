# ImportCreateResponseDataRowsWithPossibleDuplicatesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**row_index** | **int** | The staged row, counted as in skipped_rows. | 
**transaction_id** | **int** | The transaction created for it. | 
**possible_duplicates** | [**List[DuplicateCandidate]**](DuplicateCandidate.md) |  | 

## Example

```python
from orbuculum_client.models.import_create_response_data_rows_with_possible_duplicates_inner import ImportCreateResponseDataRowsWithPossibleDuplicatesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCreateResponseDataRowsWithPossibleDuplicatesInner from a JSON string
import_create_response_data_rows_with_possible_duplicates_inner_instance = ImportCreateResponseDataRowsWithPossibleDuplicatesInner.from_json(json)
# print the JSON string representation of the object
print(ImportCreateResponseDataRowsWithPossibleDuplicatesInner.to_json())

# convert the object into a dict
import_create_response_data_rows_with_possible_duplicates_inner_dict = import_create_response_data_rows_with_possible_duplicates_inner_instance.to_dict()
# create an instance of ImportCreateResponseDataRowsWithPossibleDuplicatesInner from a dict
import_create_response_data_rows_with_possible_duplicates_inner_from_dict = ImportCreateResponseDataRowsWithPossibleDuplicatesInner.from_dict(import_create_response_data_rows_with_possible_duplicates_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


