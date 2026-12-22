# ImportCreateResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**inserted_count** | **int** |  | 
**rounded_count** | **int** | Inserted rows whose written amount differs from the network amount because it was rounded to the precision of the account currency. 0 when there are none or nothing was inserted. | [optional] 
**imported_count** | **int** |  | 
**skipped_count** | **int** |  | 
**refused_count** | **int** | Rows of this commit that were refused: the number of skipped_rows items whose reason is not already_existed. 0 when no row was refused. A refused row was not written; skipped_rows names each one and its reason. | 
**transaction_ids** | **List[int]** |  | 
**skipped_rows** | [**List[ImportCreateResponseDataSkippedRowsInner]**](ImportCreateResponseDataSkippedRowsInner.md) |  | 
**rows_with_possible_duplicates** | [**List[ImportCreateResponseDataRowsWithPossibleDuplicatesInner]**](ImportCreateResponseDataRowsWithPossibleDuplicatesInner.md) | Inserted rows with a source id that may duplicate unkeyed transactions (same money account, side and amount, dates within 1 day). Absent when there are none. | [optional] 
**date_from** | **str** |  | [optional] 
**date_to** | **str** |  | [optional] 
**reconciliation_adjustment** | [**ImportCreateResponseDataReconciliationAdjustment**](ImportCreateResponseDataReconciliationAdjustment.md) |  | 
**closing_balance_comparison** | [**ImportCreateResponseDataClosingBalanceComparison**](ImportCreateResponseDataClosingBalanceComparison.md) |  | [optional] 
**warnings** | [**List[ImportCreateResponseDataWarningsInner]**](ImportCreateResponseDataWarningsInner.md) | Non-blocking: names the adjustment posted for the statement&#39;s closing-balance difference. Absent when there are none. | [optional] 

## Example

```python
from orbuculum_client.models.import_create_response_data import ImportCreateResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCreateResponseData from a JSON string
import_create_response_data_instance = ImportCreateResponseData.from_json(json)
# print the JSON string representation of the object
print(ImportCreateResponseData.to_json())

# convert the object into a dict
import_create_response_data_dict = import_create_response_data_instance.to_dict()
# create an instance of ImportCreateResponseData from a dict
import_create_response_data_from_dict = ImportCreateResponseData.from_dict(import_create_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


