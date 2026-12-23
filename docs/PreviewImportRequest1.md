# PreviewImportRequest1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 
**account_id** | **int** | Target account ID | 
**import_type** | **str** | Import source. API sources, no file: tronscan (a TRON address, TRC20 token transfers) or etherscan (an Ethereum address, ETH or ERC-20 token transfers). File sources: csv or excel, which need the statement file; this JSON body cannot carry it: over HTTP send it as the import_file part of a multipart/form-data request to this operation, and a tool client passes it through its own file parameter. csv also requires csv_separator (coma or semicolon). A file that is not the fixed 7-column template also needs mapping. A blockchain import posts a token quantity only into an account whose currency is that token or the currency the token is pegged to: the token&#39;s symbol must equal the account currency&#39;s code, case-insensitively (USDT into a USDT or ₮ account, native ETH into an ETH or Ξ account), or the token must be pegged to it (USDT and USDC to USD), and then its quantity is posted 1:1, by the peg, never by a rate. Any other token, or one whose symbol the explorer does not report, is refused and never converted by a rate: the 200 preview carries one critical stat_list row naming the token, the account currency and that nothing is imported, and stages nothing. | 
**timezone** | **str** | User timezone | [optional] 
**with_already_imported** | **bool** | Ignored since 0.213.0: every row is staged; rows already imported carry is_imported&#x3D;true and match_level&#x3D;key. | [optional] 
**check_duplicated** | **bool** | Match rows to the book at levels exact, fuzzy (date window) and group, and return the reverse list. Then a near step leaves unselected (is_deleted true) every row still selected that nearly matches a posting — same side, date up to 3 days, amount up to two units of the account currency&#39;s last decimal — and names that posting in possible_duplicate_of; one posting serves at most one row, and exact and fuzzy results are never changed. | [optional] 
**mapping** | **object** | Optional, csv/excel only. JSON object. Field keys (when, counterparty, project, comment, counterparty amount, amount, deposits, withdrawals, balance) name a column header; the header row is the first row holding every mapped header, and rows above it are skipped. when is required, and either amount (signed: negative &#x3D; withdrawal) or both deposits and withdrawals. Option keys: date_format (dd/mm/yyyy, dd.mm.yyyy or dd-mm-yyyy: dates read day-first only) and decimal_separator (. or ,: the other one is the thousands separator). Example: {\&quot;when\&quot;:\&quot;Date\&quot;,\&quot;amount\&quot;:\&quot;Amount\&quot;}. Absent: the fixed 7-column template. | [optional] 
**closing_balance** | **str** | Optional statement closing balance; send with closing_balance_at. | [optional] 
**closing_balance_at** | **str** | Optional time of the closing balance, Y-m-d H:i:s or Y-m-d, in the request timezone; a date-only value means the end of that day in the request timezone, but never later than the moment of the preview. | [optional] 
**account_address** | **str** | tronscan only, required for it: the TRON wallet address (T...) whose TRC20 transfers are imported. | [optional] 
**trc_hash** | **str** | tronscan only, required for it: the TRC20 token contract id to import (one token per import, e.g. USDT&#39;s). | [optional] 
**address** | **str** | etherscan only, required for it: the Ethereum address (0x followed by 40 hex characters) whose transfers are imported; any other form is reported as a critical error in the 200 preview, not as a 400. | [optional] 
**token_address** | **str** | etherscan only, required for it: eth for native ETH transfers, an ERC-20 token contract address for that token&#39;s transfers (USDT: 0xdAC17F958D2ee523a2206206994597C13D831ec7, USDC: 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48), or custom together with custom_token_address. | [optional] 
**custom_token_address** | **str** | etherscan, read only when token_address is custom: the ERC-20 token contract address to import. | [optional] 
**api_key** | **str** | etherscan only, optional: the caller&#39;s Etherscan API key, sent to Etherscan as is; when omitted or empty, the key stored for the workspace with /api/import/set-etherscan-key is used, and with none stored an empty key is sent. | [optional] 
**import_period** | **str** | Period to import as &lt;from&gt; - &lt;to&gt;, read in the request timezone: Y-m-d H:i:s - Y-m-d H:i:s, or Y-m-d - Y-m-d when time_from and time_to are sent. Omitted or empty: the last month up to now. | [optional] 
**time_from** | **str** | HH:MM. Used only when time_from and time_to are both sent and import_period is set (import_period then holds dates only): the period starts at time_from on its first day. | [optional] 
**time_to** | **str** | HH:MM. Used only when time_from and time_to are both sent and import_period is set: the period ends at time_to (its 59th second) on its last day. | [optional] 

## Example

```python
from orbuculum_client.models.preview_import_request1 import PreviewImportRequest1

# TODO update the JSON string below
json = "{}"
# create an instance of PreviewImportRequest1 from a JSON string
preview_import_request1_instance = PreviewImportRequest1.from_json(json)
# print the JSON string representation of the object
print(PreviewImportRequest1.to_json())

# convert the object into a dict
preview_import_request1_dict = preview_import_request1_instance.to_dict()
# create an instance of PreviewImportRequest1 from a dict
preview_import_request1_from_dict = PreviewImportRequest1.from_dict(preview_import_request1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


