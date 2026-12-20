# UpdateScheduledTransactionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 
**id** | **int** | Scheduled transaction ID | 
**edit_type** | **int** | Edit type: 1&#x3D;ALL, 2&#x3D;SINGLE, 3&#x3D;THIS_AND_FUTURE | 
**trx_id** | **int** | Transaction ID (required for edit_type&#x3D;2; for edit_type&#x3D;3 the occurrence to split at — required unless dt is after the series start; with it, omitted fields keep the schedule&#39;s current values) | [optional] 
**trx_id_2** | **int** | Second transaction ID for intermediary (edit_type&#x3D;2) | [optional] 
**override** | **bool** | Override edited transactions: false keeps the occurrences listed by GET /api/scheduled-transaction/edited-occurrences; true overwrites them. Accepts true/false, 1/0, \&quot;true\&quot;/\&quot;false\&quot;, \&quot;1\&quot;/\&quot;0\&quot;. Omitted or null → false. | [optional] 
**sender_account_id** | **int** | Sender account ID | [optional] 
**receiver_account_id** | **int** | Receiver account ID | [optional] 
**sender_amount** | **str** | Sender amount | [optional] 
**receiver_amount** | **str** | Receiver amount | [optional] 
**dt** | **datetime** | Schedule date/time. Accepted formats: \&quot;YYYY-MM-DD\&quot; (interpreted as midnight in the timezone field), \&quot;YYYY-MM-DD HH:MM:SS\&quot;, \&quot;YYYY-MM-DDTHH:MM:SS\&quot; (ISO 8601), with optional Z/offset suffix. A Z/offset suffix identifies an instant and is stored as the wall-clock of that instant in the &#x60;timezone&#x60; field; a value without a suffix is taken as a wall-clock in &#x60;timezone&#x60; directly. For edit_type&#x3D;3: the start of the new series (default: the trx_id occurrence&#39;s date/time); without trx_id it is also the split point and must fall on a day after the series start. | [optional] 
**time** | **str** | Time | [optional] 
**timezone** | **str** | Timezone | [optional] 
**schedule_type** | **int** | Schedule type (1-8) | [optional] 
**schedule_interval** | **int** | Interval for TYPE_OTHER(8) | [optional] 
**schedule_interval_type** | **int** | Interval type for TYPE_OTHER(8): 1&#x3D;day, 2&#x3D;week, 3&#x3D;month, 4&#x3D;year | [optional] 
**schedule_interval_specific** | **str** | Used only when schedule_type&#x3D;8 and schedule_interval_type is 2, 3 or 4 (ignored otherwise; for types 1-7 the service derives it). Week (2): comma-separated ISO weekdays, 1&#x3D;Mon … 7&#x3D;Sun, e.g. \&quot;1,3,5\&quot;. Month (3): day of month \&quot;N\&quot;, or \&quot;-N\&quot; counted from the month end (\&quot;-1\&quot; &#x3D; last day). Year (4): \&quot;D_M\&quot;, day then month, e.g. \&quot;15_3\&quot; &#x3D; 15 March. | [optional] 
**schedule_end_type** | **int** | End type: 1&#x3D;never, 2&#x3D;date, 3&#x3D;repeat. Only a custom schedule can end: 2 or 3 requires schedule_type 8 and is refused with 422 for schedule_type 1-7, where 1 or null is accepted and ignored. On update the type is the request&#39;s schedule_type, or the schedule&#39;s current type when schedule_type is omitted. | [optional] 
**schedule_end_specific** | **str** | End date (YYYY-MM-DD, the series&#39; last day: an occurrence at any time of that day is included) or repeat count. Read only with schedule_type 8 and schedule_end_type 2 or 3; ignored otherwise. | [optional] 
**comment** | **str** | Comment | [optional] 
**description** | **str** | Description | [optional] 
**project_id** | **int** | Project ID | [optional] 
**subtab** | **str** | The transaction-modal sub-tab. ACCEPTED AND IGNORED on update — slot eligibility rules run on create only, and a submitted sub-tab never exempts an update from the direction floor. Edit-only sub-tabs (editing, edit_double_income, edit_double_expenses, edit_any) are rejected. | [optional] 

## Example

```python
from orbuculum_client.models.update_scheduled_transaction_request import UpdateScheduledTransactionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateScheduledTransactionRequest from a JSON string
update_scheduled_transaction_request_instance = UpdateScheduledTransactionRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateScheduledTransactionRequest.to_json())

# convert the object into a dict
update_scheduled_transaction_request_dict = update_scheduled_transaction_request_instance.to_dict()
# create an instance of UpdateScheduledTransactionRequest from a dict
update_scheduled_transaction_request_from_dict = UpdateScheduledTransactionRequest.from_dict(update_scheduled_transaction_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


