Beat: web
Angle: the lane the picker scored strongest for this reader's paper this hour

## Jira automation calls with trailing slashes fail on December 8
From December 8, the [Automation REST API](https://developer.atlassian.com/cloud/jira/platform/changelog/) matches request paths exactly, so a trailing slash turns a working call into a 403 Forbidden. Any script calling automation rules through the API needs its trailing slashes gone before then.
- https://developer.atlassian.com/cloud/jira/platform/changelog/ (published 2026-12-02)
