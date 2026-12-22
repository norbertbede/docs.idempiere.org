---
sidebar_position: 50
description: Read the open sessions through the REST API and log out web UI users server by server before you stop, update or restart iDempiere.
tags: [technical]
applies_to: ">=10"
last_reviewed: 2026-11-08
---
# Log out users before server maintenance

This guide shows how a deployment script can read the open login sessions through the REST API, log out the web UI users of one server after a countdown, and take the servers down one after the other. Applies to iDempiere 10 and later with the REST plugin.

<!-- TODO: verify: the earliest version where this works. IDEMPIERE-5811 fixed the kill session feature in iDempiere 10. -->

The script uses the Kill All Session process of the [Active Login Session List](/docs/new-features/v1.0/activesessionlist) feature. [How Kill All Session works](#how-kill-all-session-works) explains what the process does and what it does not do.

<!-- TODO: verify: the calls and the script on this page are based on the iDempiere core and REST plugin code. They were not tested on a running cluster. -->

## When this does not apply

- **REST and web service clients.** The process logs out web UI (ZK) sessions only. Stop or pause REST clients in your own way.
- **Logging out some users only.** Kill All Session logs out every web UI session on a server, from all Tenants. To keep some sessions, run Kill Current Session for each session you want to end. See [Limits](#limits).
- **Keeping users out.** The process ends sessions. It does not stop users from logging in again. Stop new logins on the server at the load balancer, as described below.

## Before you start

- The [iDempiere REST plugin](https://github.com/bxservice/idempiere-rest) is installed on every server.
- A User with the System role. Kill All Session and the session list are available to the System role only.
- A cluster message service is active on all servers, such as Hazelcast or Redis. With it, a REST call that lands on any server can log out the users of another server. Without it, send each call directly to the server you want to clear. See [Without a cluster message service](#without-a-cluster-message-service).
- Your script can map an iDempiere server name to the node in your infrastructure. iDempiere names a server by host name and IP address, for example `node2:10.0.0.12`.
- `curl` and `jq` on the machine that runs the script.

## How Kill All Session works

The Active Session window has two toolbar processes that log out sessions:

| Process | Process slug | Who is logged out | Parameter |
| --- | --- | --- | --- |
| Kill Current Session | `kill-current-session` | The selected session only | `TimeOutInSeconds`, mandatory |
| Kill All Session | `kill-all-session` | All web UI sessions on the server of the selected session | `TimeOutInSeconds`, optional, default 0 |

`TimeOutInSeconds` is the countdown in seconds before the logout.

Neither process has a server parameter. Kill All Session reads the server name (`AD_Session.ServerName`) of the selected session and targets that server. It does not use the User, Tenant or Role of that session. In the REST API, the `record-id` field takes the place of the selected row.

Kill All Session does not filter by Tenant, Organization, Role or User. Every web UI session on the target server is logged out, from all Tenants.

:::warning

If your own web UI session runs on the target server, Kill All Session logs you out too. Your REST session is not logged out.

:::

<!-- TODO: verify at runtime: the admin's own web UI session gets the countdown when it runs on the target server. -->

### What users see

Users on the target server see a window with the text "You will be logged out in", a countdown in minutes and seconds, and the text "Save Your Work!!". They can keep working and save during the countdown.

When the countdown ends, iDempiere logs the user out in the same way as the Log Out menu entry. It closes the `AD_Session` record, invalidates the HTTP session and sends the browser to the login page, or to the SSO logout page for SSO users. Changes that the user has not saved are lost.

### How the message reaches the server

The process does not end sessions on the server side. It sends one broadcast message with the target server name:

1. When a user logs in, the server writes its own name into `AD_Session.ServerName`. The name is the host name and IP address, for example `node2:10.0.0.12`.
2. The process runs on the server that receives the REST call. It reads the server name from the session you pass and publishes a message with that name.
3. The cluster message service delivers the message to all servers.
4. Each server compares the name with its own. Only the matching server shows the countdown to its web UI users.

If a server was restarted with a new IP address, older session rows still show the old name. A message with the old name reaches no server.

The process always returns "Session Time Out Initiated", also when the message reaches no server or no session was passed. Check the session list after the countdown.

## How the sequence works

For each server, one after the other:

1. Stop new logins on the server at the load balancer, and keep the existing connections.
2. Run Kill All Session for the server. Users see a countdown and are logged out when it ends.
3. Wait for the countdown, then check that no open sessions are left on the server.
4. Stop, update or restart the server.
5. Check that the server is up, then allow logins on it again.
6. Continue with the next server.

Users who log in again during the run land on a server that is still up. When that server is cleared later, they are logged out a second time. If you need everyone out at once, for example for a database migration, see [Log out all servers at once](#log-out-all-servers-at-once).

## Example timeline

This example has three servers with one web UI user each. The script runs Kill All Session with a countdown of one minute (`timeOutInSeconds: 60`) and starts the next server every two minutes. The restart of each server fits into the minute after its countdown.

The session list at the start:

| `AD_Session_ID` | User | `ServerName` |
| --- | --- | --- |
| 1001 | Anna | `node1:10.0.0.11` |
| 1002 | Ben | `node2:10.0.0.12` |
| 1003 | Cara | `node3:10.0.0.13` |

The `record-id` of each call is only the pointer to a server. Kill All Session reads the `ServerName` of that session and logs out every web UI session on the server, not only the session you pass.

| Time | Script | `record-id` | Target server | What happens |
| --- | --- | --- | --- | --- |
| 0:00 | Stop new logins on node1, run Kill All Session | 1001 | `node1:10.0.0.11` | Anna sees the countdown. Ben and Cara see nothing. |
| 1:00 | Wait | | | Anna is logged out. Session 1001 is closed. |
| 1:30 | Stop and restart node1 | | | Anna logs in again. The load balancer sends her to node2, and she gets session 1004 on `node2:10.0.0.12`. |
| 2:00 | Allow logins on node1, stop new logins on node2, run Kill All Session | 1002 | `node2:10.0.0.12` | Ben and Anna both see the countdown, because both sessions run on node2. |
| 3:00 | Wait | | | Ben and Anna are logged out. Sessions 1002 and 1004 are closed. |
| 3:30 | Stop and restart node2 | | | Anna and Ben log in again on node1, which is up again. |
| 4:00 | Allow logins on node2, stop new logins on node3, run Kill All Session | 1003 | `node3:10.0.0.13` | Cara sees the countdown. Anna and Ben on node1 see nothing. |
| 5:00 | Wait | | | Cara is logged out. Session 1003 is closed. |
| 5:30 | Stop and restart node3, allow logins on node3 | | | All three servers run the new version. |

Some points the example shows:

- At 2:00, `record-id` 1004 would have the same effect as 1002. Both sessions run on node2.
- Anna is logged out twice, because she logged in again on a server that was not cleared yet. A longer gap between servers does not change this. To log out everyone only once, see [Log out all servers at once](#log-out-all-servers-at-once).
- If the script read the session list only at the start, it would still pass 1002 at 2:00. That works, because session 1002 still points to node2.
- If the script passed 1001 at 2:00, the call would target node1 again. The server name comes from the session, not from the order of the calls.

:::note

The two-minute steps assume that each server restarts within one minute. The example script starts the next server only after `wait_server_up` returns, and it waits `COUNTDOWN + GRACE` seconds before the check. With `COUNTDOWN=60` and `GRACE=60`, each server takes two minutes plus the time to stop, update and start it.

:::

### Three users per server

The same run with three users on each server. The script reads the session list once at the start and passes the newest session of each server.

The session list at the start:

| `AD_Session_ID` | User | `ServerName` |
| --- | --- | --- |
| 1001 | Anna | `node1:10.0.0.11` |
| 1002 | Ben | `node1:10.0.0.11` |
| 1003 | Cara | `node1:10.0.0.11` |
| 1004 | Dan | `node2:10.0.0.12` |
| 1005 | Eva | `node2:10.0.0.12` |
| 1006 | Filip | `node2:10.0.0.12` |
| 1007 | Gita | `node3:10.0.0.13` |
| 1008 | Hugo | `node3:10.0.0.13` |
| 1009 | Ida | `node3:10.0.0.13` |

The script passes 1003, 1006 and 1009, the newest session of each server. Any other session of the same server would have the same effect.

| Time | Script | `record-id` | Target server | What happens |
| --- | --- | --- | --- | --- |
| 0:00 | Stop new logins on node1, run Kill All Session | 1003 | `node1:10.0.0.11` | Anna, Ben and Cara see the countdown. |
| 1:00 | Wait | | | Anna, Ben and Cara are logged out. |
| 1:30 | Stop and restart node1 | | | Anna and Ben log in again on node2 and get sessions 1010 and 1011. Cara does not log in again. |
| 2:00 | Allow logins on node1, stop new logins on node2, run Kill All Session | 1006 | `node2:10.0.0.12` | Dan, Eva, Filip, Anna and Ben see the countdown. |
| 3:00 | Wait | | | All five are logged out. |
| 3:30 | Stop and restart node2 | | | Anna, Ben and Dan log in again on node1. Eva logs in again on node3 and gets session 1012. |
| 4:00 | Allow logins on node2, stop new logins on node3, run Kill All Session | 1009 | `node3:10.0.0.13` | Gita, Hugo, Ida and Eva see the countdown. Anna, Ben and Dan on node1 see nothing. |
| 5:00 | Wait | | | All four are logged out. |
| 5:30 | Stop and restart node3, allow logins on node3 | | | All three servers run the new version. |

Three calls to Kill All Session end 12 sessions of 9 users. Anna, Ben and Eva are logged out twice. The number of calls depends on the number of servers, not on the number of users.

:::warning

The countdown and the logout run in the user's browser session on that server. If the load balancer cuts the existing connections to the server before the countdown ends, users lose their session without the countdown, and unsaved changes are lost. Set the load balancer so it only stops new sessions and keeps existing ones until step 4.

:::

<!-- TODO: verify: how common load balancers behave here. For example, check whether an AWS ALB target in "draining" state still receives requests from sticky sessions, and how HAProxy "drain" mode and Kubernetes readiness changes behave. -->

## Log in

Log in with the System role and keep the token.

```bash
BASE=https://erp.example.com/api/v1

TOKEN=$(curl -s -X POST "$BASE/auth/tokens" \
  -H 'Content-Type: application/json' \
  -d '{"userName":"SuperUser","password":"***",
       "parameters":{"clientId":0,"roleId":0,"organizationId":0}}' | jq -r .token)
```

Keep the password in a secret store, not in the script.

## Read the session list

Read the open sessions, newest first:

```bash
curl -s -G "$BASE/models/AD_Session" \
  -H "Authorization: Bearer $TOKEN" \
  --data-urlencode '$filter=Processed eq false' \
  --data-urlencode '$orderby=Created desc' \
  --data-urlencode '$select=AD_Session_ID,ServerName,Created'
```

For each server, use the newest open session. Kill All Session reads the server name from the session you pass. After a server restart with a new IP address, older rows still show the old name and reach no server.

A server without open sessions does not appear in the list. You can take it down without a logout step.

## Log out one server

Run Kill All Session with the `AD_Session_ID` of a session on that server as `record-id`. `timeOutInSeconds` is the countdown in seconds.

`record-id` is the REST plugin field for the record a process runs on. It is the same as selecting a row in the Active Session window before you click the toolbar process. Kill All Session reads the `ServerName` of that session and logs out all web UI sessions on that server. The session you pass is only the pointer to the server, and it does not need to belong to a particular user.

```bash
curl -s -X POST "$BASE/processes/kill-all-session" \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"record-id": 1234567, "timeOutInSeconds": 300}'
```

The load balancer can send this call to any server. See [How the message reaches the server](#how-the-message-reaches-the-server).

## Check that the server is empty

After the countdown, read the open sessions of that server again:

```bash
curl -s -G "$BASE/models/AD_Session" \
  -H "Authorization: Bearer $TOKEN" \
  --data-urlencode "\$filter=Processed eq false AND ServerName eq 'node2:10.0.0.12'" \
  --data-urlencode '$select=AD_Session_ID,AD_User_ID,Created'
```

Do not wait for an empty list without a time limit. Some rows can stay open:

- REST and web service sessions, including your own if it runs on that server.
- Sessions whose browser was closed. They end with the HTTP session timeout.
- Sessions that were never closed, for example after a crash.

Wait for the countdown plus a grace period, then log the rows that are left and continue.

## Example script

The script runs the whole sequence for all servers that have open sessions. Replace the functions in the first block with the commands of your infrastructure.

```bash title="rolling-logout.sh"
#!/usr/bin/env bash
set -euo pipefail

BASE=${BASE:-https://erp.example.com/api/v1}
COUNTDOWN=${COUNTDOWN:-300}   # seconds users get to save their work
GRACE=${GRACE:-30}            # extra seconds before the check

# --- Replace these with your infrastructure commands -----------------
# $1 is the iDempiere server name, for example node2:10.0.0.12
stop_new_logins()  { echo "TODO: stop new logins on $1 at the load balancer"; }
stop_server()      { echo "TODO: stop, update or restart $1"; }
wait_server_up()   { echo "TODO: wait until $1 answers its health check"; }
allow_logins()     { echo "TODO: allow logins on $1 at the load balancer"; }
# ---------------------------------------------------------------------

api() { curl -s -H "Authorization: Bearer $TOKEN" "$@"; }

TOKEN=$(curl -s -X POST "$BASE/auth/tokens" \
  -H 'Content-Type: application/json' \
  -d "{\"userName\":\"$IDEMPIERE_USER\",\"password\":\"$IDEMPIERE_PASSWORD\",
       \"parameters\":{\"clientId\":0,\"roleId\":0,\"organizationId\":0}}" | jq -r .token)

# Newest open session for each server: "<AD_Session_ID> <ServerName>"
SERVERS=$(api -G "$BASE/models/AD_Session" \
  --data-urlencode '$filter=Processed eq false' \
  --data-urlencode '$orderby=Created desc' \
  --data-urlencode '$select=AD_Session_ID,ServerName,Created' \
  | jq -r '[.records[]] | group_by(.ServerName)[] | first | "\(.id) \(.ServerName)"')

while read -r SESSION_ID SERVER; do
  [ -z "$SESSION_ID" ] && continue
  echo "== $SERVER"

  stop_new_logins "$SERVER"

  api -X POST "$BASE/processes/kill-all-session" \
    -H 'Content-Type: application/json' \
    -d "{\"record-id\": $SESSION_ID, \"timeOutInSeconds\": $COUNTDOWN}" | jq -r '.summary // .'

  sleep $((COUNTDOWN + GRACE))

  LEFT=$(api -G "$BASE/models/AD_Session" \
    --data-urlencode "\$filter=Processed eq false AND ServerName eq '$SERVER'" \
    --data-urlencode '$select=AD_Session_ID,AD_User_ID' | jq '[.records[]] | length')
  echo "open sessions left on $SERVER: $LEFT"

  stop_server "$SERVER"
  wait_server_up "$SERVER"
  allow_logins "$SERVER"
done <<< "$SERVERS"
```

<!-- TODO: verify: the field names in the REST responses (records, id, ServerName, summary), the slug kill-all-session and the $filter syntax for Processed. -->

The script reads the server list once at the start. A server that gets its first users during the run is not cleared.

## Log out all servers at once

For maintenance where nobody may stay logged in, such as a database migration:

1. Stop new logins on all servers.
2. Run Kill All Session once for each server, right after each other.
3. Wait for the countdown, check the session list, then stop all servers.

## Without a cluster message service

Without Hazelcast or Redis, the logout message stays on the server that receives the REST call. Send each call directly to the server you want to clear, not through the load balancer, for example `https://10.0.0.12:8443/api/v1/...`. A call through the load balancer reaches the right server only by chance, and the response looks the same in both cases.

## Limits

- There is no process that takes a server name, or a list of sessions or users, as a parameter. You cannot log out a group of users in one call. For example, logging out 3 of the users on node1 takes 3 calls to Kill Current Session, and 100 chosen users take 100 calls, one per session. One call covers many users only when you log out everyone on a server with Kill All Session.
- Only web UI (ZK) sessions are logged out. REST and web service sessions stay in the list and are not logged out.
- A session whose browser is closed or not reachable is not logged out. It ends with the normal HTTP session timeout.
- The processes end sessions only. To keep a user from logging in again, deactivate or lock the User.
- Sessions that were never closed, for example after a server crash, can stay in the list. Logging them out has no effect.

<!-- TODO: verify at runtime: a timeout of 0 logs the user out right away without a visible countdown. -->
<!-- TODO: verify at runtime: whether reloading the browser page during the countdown keeps the user logged in. -->

## Test it

Try the sequence on a test system with two servers before you use it in production:

1. Log in to the web UI on each server with a test user.
2. Run the script with `COUNTDOWN=60`.
3. Check that the test user on the first server sees the countdown and is logged out, and that the user on the second server is not logged out yet.
4. Check that a new login during the run goes to a server that is still up.

## Troubleshooting

### Nobody is logged out, but the response says "Session Time Out Initiated"

The server name of the session you passed matches no running server. The server was probably restarted with a new IP address. Read the session list again and use the newest session of that server. Also check that a cluster message service is active, or call the server directly.

### Users lose their work without seeing a countdown

The load balancer cut the existing connections before the countdown ended. Change the load balancer so it keeps existing sessions until you stop the server.

### Open sessions stay on the list after the countdown

These are usually REST sessions, sessions with a closed browser, or rows left over from a crash. They do not block the shutdown. Log them and continue.

## Related pages

- [Active Login Session List](/docs/new-features/v1.0/activesessionlist)
- [Upgrade guide](/docs/basic-installation/idempiere-upgrade-guide)
