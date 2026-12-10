# LedgerVerification

The ledger verifier's verdict (BE-311): one result per invariant and the limits of the selection mode. Returned by GET /api/transaction/verify and by the change-set gate (BE-341). BE-454: I6 (an active human rule in scope of a posting is executed, or the set links an open question) and I7 (an agent set does not change a row a human last wrote); both judge a change set and are not_applicable in id/window mode. BE-455: I3 rejects income/expense postings in a reconciliation change set (one that contains or references an assertion note or an import session); not_applicable outside one.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**verdict** | **str** | rejected if and only if at least one invariant has status fail | 
**invariants** | [**LedgerVerificationInvariants**](LedgerVerificationInvariants.md) |  | 
**limitations** | **List[str]** | What the selection mode used cannot see | 
**rules** | [**List[LedgerVerificationRulesInner]**](LedgerVerificationRulesInner.md) | BE-454: each active human rule I6 judged against a posting of the change set: applied (the posting follows it) or deferred (it does not, and the set links an open question; the posting is marked needs review). A rule the posting does not follow without an open question is an I6 offender instead. BE-456: a rule selection marks with &#x60;conflict&#x60; is deferred whenever the set links an open question, whether or not the posting follows it, and is an I6 offender otherwise. Empty outside a change set. | 

## Example

```python
from orbuculum_client.models.ledger_verification import LedgerVerification

# TODO update the JSON string below
json = "{}"
# create an instance of LedgerVerification from a JSON string
ledger_verification_instance = LedgerVerification.from_json(json)
# print the JSON string representation of the object
print(LedgerVerification.to_json())

# convert the object into a dict
ledger_verification_dict = ledger_verification_instance.to_dict()
# create an instance of LedgerVerification from a dict
ledger_verification_from_dict = LedgerVerification.from_dict(ledger_verification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


