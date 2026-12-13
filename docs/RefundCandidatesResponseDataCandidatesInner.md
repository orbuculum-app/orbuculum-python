# RefundCandidatesResponseDataCandidatesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **int** | The purchase&#39;s transaction id | 
**var_date** | **date** | The purchase&#39;s date (Y-m-d) | 
**sender_account_id** | **int** | The account that paid the purchase | 
**receiver_account_id** | **int** | The purchase&#39;s cost account (the refund&#39;s sender) | 
**comment** | **str** | The purchase&#39;s comment | 
**amount** | **str** | The purchase&#39;s amount in the cost account&#39;s currency | 
**remaining_amount** | **str** | The purchase&#39;s amount minus the refunds already linked to it, in the cost account&#39;s currency | 
**score** | **float** | Match score from 0 to 1; only candidates at or above 0.6 are returned | 
**raw_score** | **float** | Ranking score from 0 to 1 that orders the list: the evidence of score without its 0.6 floor, with the amount term graded by how close the refund is to remaining_amount, and a text term of 0.5 + 0.5 x the share of the words of text found in the comment or counterparty (0 when none is found), so a purchase that shares at least one word with text ranks above every purchase that shares none paid by the same account, with a remaining amount at most 10% above the refund and a date less than 180 days before it; may be below 0.6 | 

## Example

```python
from orbuculum_client.models.refund_candidates_response_data_candidates_inner import RefundCandidatesResponseDataCandidatesInner

# TODO update the JSON string below
json = "{}"
# create an instance of RefundCandidatesResponseDataCandidatesInner from a JSON string
refund_candidates_response_data_candidates_inner_instance = RefundCandidatesResponseDataCandidatesInner.from_json(json)
# print the JSON string representation of the object
print(RefundCandidatesResponseDataCandidatesInner.to_json())

# convert the object into a dict
refund_candidates_response_data_candidates_inner_dict = refund_candidates_response_data_candidates_inner_instance.to_dict()
# create an instance of RefundCandidatesResponseDataCandidatesInner from a dict
refund_candidates_response_data_candidates_inner_from_dict = RefundCandidatesResponseDataCandidatesInner.from_dict(refund_candidates_response_data_candidates_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


