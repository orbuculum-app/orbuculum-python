# PreviewImport200ResponseDataReconciliation

Import session summary. Per-row matches (matched_transaction_id, match_level, matched_group_ids, chain_break) are on update-table rows.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**closing_balance** | **str** | The closing_balance this preview was sent; without one, the statement rows&#39; closing balance. | [optional] 
**closing_balance_at** | **str** |  | [optional] 
**statement_closing_balance** | **str** | BE-465: the closing balance the statement&#39;s own rows give (its last row&#39;s balance); null when they give none. The import&#39;s assertion note follows it, and closing_balance only when it is null; when a typed closing_balance differs, the two fields show the difference. | [optional] 
**statement_closing_balance_at** | **str** | BE-465: the moment of the statement&#39;s last row as staged; null when statement_closing_balance is null. | [optional] 
**chain_break_count** | **int** |  | [optional] 
**reverse_list** | [**List[PreviewImport200ResponseDataReconciliationReverseListInner]**](PreviewImport200ResponseDataReconciliationReverseListInner.md) | Book postings in the statement period matched by no row; null unless check_duplicated. | [optional] 

## Example

```python
from orbuculum_client.models.preview_import200_response_data_reconciliation import PreviewImport200ResponseDataReconciliation

# TODO update the JSON string below
json = "{}"
# create an instance of PreviewImport200ResponseDataReconciliation from a JSON string
preview_import200_response_data_reconciliation_instance = PreviewImport200ResponseDataReconciliation.from_json(json)
# print the JSON string representation of the object
print(PreviewImport200ResponseDataReconciliation.to_json())

# convert the object into a dict
preview_import200_response_data_reconciliation_dict = preview_import200_response_data_reconciliation_instance.to_dict()
# create an instance of PreviewImport200ResponseDataReconciliation from a dict
preview_import200_response_data_reconciliation_from_dict = PreviewImport200ResponseDataReconciliation.from_dict(preview_import200_response_data_reconciliation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


