## WOZTELL Webhook

### Description

Through the WOZTELL webhook, you can receive webhook messages from any WOZTELL Channel, including various types such as Inbound, Outbound, and Member Update. Each message is delivered in JSON format and contains comprehensive data along with the associated event information.

![](./_assets/woztell_1.png)

**Set Up Dify Endpoint**

- Create a new endpoint with a custom name
- Input webhook path
- Link to your Dify workflow
- Configure filtering options based on Channel ID, Event Type and Message Type
- Save and copy the generated endpoint URL

⚠️ Note: Replace ```<path>``` with your custom value.

![](./_assets/woztell_2.png)
![](./_assets/woztell_3.png)

**Complete WOZTELL Configuration**

In the channel's "Environment" page, Paste the Dify endpoint URL

For more details, please refer to the official WOZTELL product documentation: https://doc.woztell.com/docs/documentations/channels/channels-webhook/#manage-webhooks-in-the-channel

![](./_assets/woztell_4.png)
