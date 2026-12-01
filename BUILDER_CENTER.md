# Builder Center submission copy

Use this after both live demos succeed. Update the learning section with what you personally observed.

## Title

SlotProof | A conference session that actually fits

## Description

Tell SlotProof when you're free and where you need to be next. It finds a session that fits both walks and shows exactly how many minutes you have to spare.

## Body

### What I built

SlotProof answers a question I had at re:Invent. If I squeeze in one more session, can I still make my next commitment? I can describe my plans in plain English and get one recommendation with a breakdown of the candidates. The demo uses a fictional agenda and walking times.

### How I built it

I used Strands Agents and Amazon Nova Lite on Amazon Bedrock. The agent converts my request into a tool call with my topic, available time, location, and next commitment. The Python tool checks the walk before and after each session. It scores feasible sessions by their smallest time margin and shows the exact reason other candidates fail. The terminal renders the decision directly from the tool output.

In my first demo, SlotProof picks the Agent Evaluation Clinic and leaves eight minutes before my 5 PM Expo commitment. When I move that commitment to 4:45 PM, every candidate fails at least one check, and SlotProof reports that no session fits.

### What I would build next

I'd import an organizer's agenda and add configurable walking buffers for crowds and accessibility needs. The same pattern could help people make tighter schedules across multi-venue events.

## Form fields and screenshots

- Repository field — paste your actual public GitHub repository URL.
- Tags — strands-agents, amazon-bedrock, agentic-ai, amazon-nova, python, if available.
- Add two screenshots in the Markdown body with the editor's image block. Use the live fit and no-fit results. Caption them “5 PM deadline leaves eight minutes” and “4:45 PM deadline leaves no feasible session.”
- Live endpoint, cover and video are optional. The terminal screenshots are the demo.
