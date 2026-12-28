# T22 Permission Matrix: Service Request

| Permission | SR Technician | SR Supervisor | SR Manager |
|---|---|---|---|
| Read | Own only | Yes (not Guest requests) | Yes |
| Write | Own only | Yes | Yes |
| Create | Yes | No | No |
| Submit / Cancel / Amend | No | No | Yes |
| Report | No | Yes | Yes |
| Export | No | No | Yes |
| Priority (perm level 1) | Read | Read, Write | Read, Write |

User Permission: tech@example.com is restricted to Customer "mayur".

## Workflow
Draft -> (Technician: Send) -> Pending Supervisor -> (Supervisor: Approve)
-> Pending Manager -> (Manager: Approve) -> Approved (docstatus 1)
