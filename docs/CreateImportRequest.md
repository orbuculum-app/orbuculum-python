# CreateImportRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 
**account_id** | **int** | Target account ID | 
**import_key** | **str** | Import key from preview step | 
**timezone** | **str** | User timezone | [optional] 
**source_type** | **str** | Import source type | [optional] 
**target_account_id** | **int** | Target account ID for AccountAssociation | [optional] 
**target_hash** | **str** | Target hash for AccountAssociation (blockchain address) | [optional] 
**data** | **object** | Last-minute edits of staged rows, applied before posting; same shape and accepted columns as update-table data. Any other key answers 400 and nothing is written. | [optional] 
**allow_duplicate** | **bool** | Write staged rows without a source id even when they are possible duplicates; such rows record the override. Without it those rows are not written: they are reported as skipped_rows reason duplicate_candidate and stay staged under this import_key, also when other rows of the commit were inserted. Repeat this request with the same import_key and allow_duplicate: true to write them, or call /api/import/cancel to discard them. | [optional] [default to False]
**assert_closing_balance** | **bool** | Assert the closing balance typed at preview (closing_balance / closing_balance_at): write its assertion note and post any difference to «Unreconciled difference». Send true only after the person has agreed to post that difference. Without it the typed balance is only compared: nothing is written for it, and data.closing_balance_comparison names the difference. To assert after an import, repeat this request with the same import_key and assert_closing_balance: true. It asserts the typed balance an earlier create of this import compared, at the moment it compared it, once; a further repeat adds nothing. This works whatever that create posted, including nothing because every row was already in the book. The difference it posts is derived from the book as it stands when the repeat runs, and data.reconciliation_adjustment names it. A repeat without it compares that balance again. When no create of this import compared a typed balance, the repeat asserts nothing and answers 400 No transactions to import. A closing balance read from the statement&#39;s balance column is asserted with or without this field. | [optional] [default to False]

## Example

```python
from orbuculum_client.models.create_import_request import CreateImportRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateImportRequest from a JSON string
create_import_request_instance = CreateImportRequest.from_json(json)
# print the JSON string representation of the object
print(CreateImportRequest.to_json())

# convert the object into a dict
create_import_request_dict = create_import_request_instance.to_dict()
# create an instance of CreateImportRequest from a dict
create_import_request_from_dict = CreateImportRequest.from_dict(create_import_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


