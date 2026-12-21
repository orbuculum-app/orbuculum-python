# UpdateImportTable200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transactions** | **List[object]** | Staged rows. network_amount: the amount the blockchain reports, a decimal string, set when rounding to the precision of the account currency changed it; null otherwise. amount_warning: a text naming the network amount, the written amount (the current target_amount) and the signed difference, written minus network; null when the two are equal, when network_amount is null and on a row imported before. is_dust: true when the amount the blockchain reports, before rounding, is below the account&#39;s dust threshold (import_dust_threshold, or the token&#39;s default, never below one unit of the account precision). possible_twin: true when the counterparty address shares its first four characters after the 0x or T lead and its last four characters with a known address (an associated counterparty, the wallet itself, or the address that first sent or received a non-dust amount) but differs from it. A row with either mark is staged with is_deleted true; send is_deleted &#39;false&#39; to select it. Both are set by Etherscan and Tronscan imports only. same_in_file_as: the ids of the other staged rows of this import, on any chunk, that carry no source id and share this row&#39;s UTC day of date, role, target_amount and comment (a missing comment counts as empty), ascending. Only rows import/create would write are compared (not deleted, not imported, not duplicated, with a target_amount); [] otherwise or when no other row matches. It is a warning only: import/create still writes every such row; send is_deleted &#39;true&#39; on a copy to leave it out. | [optional] 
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


