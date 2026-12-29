# ScheduledTransactionOccurrencesResponse

Response of GET /api/scheduled-transaction/occurrences.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** | Response of GET /api/scheduled-transaction/occurrences (HTTP 200).  Per series, its latest occurrences planned at or before now: when each was planned, its date now, and when it was confirmed. Facts only; no lateness is computed. | 
**data** | [**List[ScheduledTransactionOccurrencesResponseDataInner]**](ScheduledTransactionOccurrencesResponseDataInner.md) | One entry per scheduled transaction (series), in the order of GET /api/scheduled-transaction/get (newest start first). | 

## Example

```python
from orbuculum_client.models.scheduled_transaction_occurrences_response import ScheduledTransactionOccurrencesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ScheduledTransactionOccurrencesResponse from a JSON string
scheduled_transaction_occurrences_response_instance = ScheduledTransactionOccurrencesResponse.from_json(json)
# print the JSON string representation of the object
print(ScheduledTransactionOccurrencesResponse.to_json())

# convert the object into a dict
scheduled_transaction_occurrences_response_dict = scheduled_transaction_occurrences_response_instance.to_dict()
# create an instance of ScheduledTransactionOccurrencesResponse from a dict
scheduled_transaction_occurrences_response_from_dict = ScheduledTransactionOccurrencesResponse.from_dict(scheduled_transaction_occurrences_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


