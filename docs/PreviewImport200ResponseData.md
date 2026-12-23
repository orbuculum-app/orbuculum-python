# PreviewImport200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**import_key** | **str** |  | [optional] 
**has_transactions** | **bool** |  | [optional] 
**source_type** | **str** |  | [optional] 
**target_account_id** | **int** |  | [optional] 
**target_hash** | **str** |  | [optional] 
**stat** | **object** | Import report. stat_list carries an error row for failed on-chain transactions skipped and for a source cut at the import limit, and a warning row counting the amounts rounded to the precision of the account currency. It also carries a warning row counting the rows below the account&#39;s dust threshold and one counting the rows from a possible twin address (an address that differs from a known address but shares at least its first three characters after the 0x or T lead and at least its last four characters with it; known addresses are the wallet, its associated counterparties, the counterparties of its transfers of the imported token before the period and of ETH, USDT and USDC (on Tron: USDT and USDC) up to its end, read from the explorer, and those of the period); both kinds of rows are staged unselected. With check_duplicated, a warning row counts the rows that nearly match a posting already in the book (date up to 3 days, amount up to two units of the last decimal) and are left unselected; when a posting it names is also the match of another row, its message adds a sentence with the number of such rows. When the earlier transfers could not be read, a warning row says that the rows were checked against this period only. An import posted 1:1 by a token&#39;s peg to the account currency (USDT or USDC into a USD account) carries one warning row naming the token, the account currency and that a deviation of the token price from the peg is not reflected; its count is the rows selected for import. A critical_error item may carry an optional hint, for an agent: a csv/excel file sent without mapping whose columns are not the fixed 7-column template gets the valid mapping form and an example there; its message is unchanged. An import refused for its token carries only that critical row (type critical_error). | [optional] 
**reconciliation** | [**PreviewImport200ResponseDataReconciliation**](PreviewImport200ResponseDataReconciliation.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.preview_import200_response_data import PreviewImport200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of PreviewImport200ResponseData from a JSON string
preview_import200_response_data_instance = PreviewImport200ResponseData.from_json(json)
# print the JSON string representation of the object
print(PreviewImport200ResponseData.to_json())

# convert the object into a dict
preview_import200_response_data_dict = preview_import200_response_data_instance.to_dict()
# create an instance of PreviewImport200ResponseData from a dict
preview_import200_response_data_from_dict = PreviewImport200ResponseData.from_dict(preview_import200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


