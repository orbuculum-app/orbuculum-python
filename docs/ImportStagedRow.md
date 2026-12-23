# ImportStagedRow

A staged import row as POST /api/import/update-table answers it; every key is always present.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Id of the staged row; the key of its edit in the request&#39;s data. | 
**var_date** | **int** | Date of the operation as a Unix timestamp. | 
**comment** | **str** | Comment of the operation. | 
**counterparty_id** | **int** | Account chosen as the counterparty; null until one is set. | 
**label_id** | **int** | Label (tag) the operation is booked under. | 
**target_amount** | **str** | Amount written to the import&#39;s account, an unsigned decimal string; role gives its direction. | 
**counterparty_amount** | **str** | Amount on the counterparty account, a decimal string. | 
**balance_before** | **str** | Balance of the import&#39;s account before this row, a decimal string; null when it was not computed. | 
**hash** | **str** | Identifier of the operation in its source, such as a transaction hash. | 
**initial_data** | **str** | The source row as read, as JSON text (a string, not an object). | 
**import_key** | **str** | Key of the import session the row belongs to. | 
**is_imported** | **bool** | True when the operation is already in the books. | 
**is_deleted** | **bool** | True when the row is left out of the import; an edit sends is_deleted &#39;true&#39; or &#39;false&#39; to change it. | 
**chunk_number** | **int** | Number of the chunk (page) the row is on, from 1. | 
**role** | **str** | Side of the import&#39;s account: sender for an outgoing operation, receiver for an incoming one. | 
**counterparty_hash** | **str** | Identifier of the counterparty in the source, such as an address. | 
**is_duplicated** | **bool** | True when the row matches an operation already in the books. | 
**account_id** | **int** | Account the import writes to. | 
**key_ordinal** | **int** | Ordinal of the row among rows with the same idempotency key, from 1. | 
**source_row** | **int** | Row number in the statement file; null when the source has none. | 
**statement_balance** | **str** | Running balance the statement gives after this row, a decimal string; null when the statement gives none. | 
**chain_break** | **bool** | True when the row breaks the statement&#39;s balance chain; create skips such a row. | 
**matched_transaction_id** | **int** | Posting in the books this row matched; null when unmatched. | 
**match_level** | **str** | How the row matched the books; null when unmatched. | 
**matched_group_ids** | **List[int]** | Ids of the postings of a group match; null when none was recorded. | 
**is_refund** | **bool** | True when the row is booked as a refund. | 
**network_amount** | **str** | The amount the blockchain reports, a decimal string, set when rounding to the precision of the account currency changed it; null otherwise. | 
**is_dust** | **bool** | True when the amount the blockchain reports, before rounding, is below the account&#39;s dust threshold (import_dust_threshold, or the token&#39;s default, never below one unit of the account precision); a row with this mark is staged with is_deleted true (send is_deleted &#39;false&#39; to select it), and the mark is set by Etherscan and Tronscan imports only. | 
**possible_twin** | **bool** | True when the counterparty address differs from a known address but shares at least its first three characters after the 0x or T lead and at least its last four characters with it (a known address is an associated counterparty, the wallet itself, or the address that first sent or received a non-dust amount, in the period or in the wallet&#39;s transfers of this token and of ETH, USDT and USDC read from the explorer; when look-alike addresses moved dust only, all of them are marked); a row with this mark is staged with is_deleted true (send is_deleted &#39;false&#39; to select it), and the mark is set by Etherscan and Tronscan imports only. | 
**twin_of** | **str** | The known address a possible_twin row imitates, lower-case for 0x addresses; null on other rows, and on a possible_twin row when only dust from look-alike addresses was seen, so the original is not known. | 
**possible_duplicate_of** | **int** | With check_duplicated: the book posting this row nearly matches — same side of the account, date up to 3 days and amount up to two units of the account currency&#39;s last decimal away. The preview&#39;s near step stages such a row with is_deleted true (send is_deleted &#39;false&#39; to select it again). The step pairs rows and postings as a whole and may move exact and fuzzy pairs in memory only, so this can also be the matched_transaction_id of another row. Set at preview only and kept through edits; null on every other row. | 
**amount_warning** | **str** | A text naming the network amount, the written amount (the current target_amount) and the signed difference, written minus network; null when the two are equal, when network_amount is null and on a row imported before. | 
**same_in_file_as** | **List[int]** | The ids of the other staged rows of this import, on any chunk, that carry no source id and share this row&#39;s UTC day of date, role, target_amount and comment (a missing comment counts as empty), ascending; only rows import/create would write are compared (not deleted, not imported, not duplicated, with a target_amount), [] otherwise or when no other row matches; it is a warning only, as import/create still writes every such row (send is_deleted &#39;true&#39; on a copy to leave it out). | 

## Example

```python
from orbuculum_client.models.import_staged_row import ImportStagedRow

# TODO update the JSON string below
json = "{}"
# create an instance of ImportStagedRow from a JSON string
import_staged_row_instance = ImportStagedRow.from_json(json)
# print the JSON string representation of the object
print(ImportStagedRow.to_json())

# convert the object into a dict
import_staged_row_dict = import_staged_row_instance.to_dict()
# create an instance of ImportStagedRow from a dict
import_staged_row_from_dict = ImportStagedRow.from_dict(import_staged_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


