# Merrindah Cold Supply: Operations Blueprint

## 1. Company

Merrindah Cold Supply is a distributor of chilled, frozen and ambient groceries. It supplies 412 independent shops across inland New South Wales and northern Victoria. It employs 236 people. It stocks 3,900 product lines from 145 suppliers.

## 2. Sites

| Site | Function | Capacity | Hours |
|---|---|---|---|
| Corrabel | Main distribution centre and head office | 5,200 pallets: 2,100 chilled, 1,900 frozen, 1,200 ambient | 24 hours, Sunday 18:00 to Saturday 14:00 |
| Tarrigan Creek | Southern depot | 1,100 pallets: 600 chilled, 500 frozen | 02:00 to 18:00, Monday to Saturday |
| Wirrabilla | Western cross-dock | 240 pallets, chilled and frozen | 01:00 to 11:00, Monday to Saturday |

Corrabel supplies Tarrigan Creek and Wirrabilla by nightly linehaul. Corrabel and Tarrigan Creek each have a standby generator with 36 hours of fuel. Wirrabilla has a connection point for a hired generator. All sites have a fixed internet link and a mobile backup link.

The computer room is at Corrabel. Backup copies are held at Tarrigan Creek and with a hosting provider.

## 3. Fleet

- 38 refrigerated rigid trucks with two temperature zones: 22 at Corrabel, 10 at Tarrigan Creek, 6 at Wirrabilla.
- 7 prime movers and 9 refrigerated trailers for linehaul and supplier collections.
- 4 refrigerated vans for small drops and urgent deliveries.

Each truck carries a location unit, two air temperature sensors, a handheld probe and a driver tablet. Trucks are serviced every 20,000 km.

## 4. Systems

**Ordering.** Takes orders from shops by web, mobile app and telephone entry. Holds the product catalogue, prices and order history. Hosted by an external provider. Cut-off is 15:00 for next-day delivery.

**Warehouse.** Holds stock by location, batch and use-by date. Produces pick lists, directs putaway and records despatch. Runs on servers at Corrabel.

**Temperature monitoring.** Collects readings from 164 fixed sensors every five minutes and from vehicle sensors every ten minutes. Sends alarms to the control desk and on-call phones. Keeps readings for seven years. Runs on a server at Corrabel with a hosted copy. Sensors store 72 hours of readings when disconnected.

**Routing.** Builds delivery runs from confirmed orders, truck capacity, driver hours and delivery windows. Sends runs to driver tablets. Hosted by an external provider.

**Billing.** Creates invoices from proof of delivery, applies payments and credits, and issues statements. Runs on servers at Corrabel. Invoices are issued daily at 19:00. Standard terms are 21 days.

**Supplier portal.** Issues purchase orders to suppliers. Receives order confirmations, delivery bookings and batch documents. Hosted by an external provider.

**Customer accounts.** Holds shop details, contacts, delivery instructions, terms, credit limits and logins. Runs on servers at Corrabel, with a copy sent to ordering every hour.

**Payroll.** Calculates wages from rosters and time clock records. Pays weekly on Thursday. Hosted by an external provider.

## 5. Dependencies

| System | Needs | Feeds |
|---|---|---|
| Sign-in and network | Power, internet links | All systems |
| Temperature monitoring | Power, network at sensor points | Warehouse stock release, quality records |
| Warehouse | Sign-in, network, scanners | Routing, billing, supplier portal, ordering stock levels |
| Customer accounts | Sign-in, network | Ordering, routing, billing |
| Ordering | Customer accounts, warehouse stock levels | Warehouse, routing |
| Routing | Ordering, warehouse, customer accounts | Driver tablets, despatch |
| Supplier portal | Sign-in, warehouse stock levels | Warehouse receiving |
| Billing | Proof of delivery, customer accounts, ordering prices | Bank files, statements |
| Payroll | Time clocks, rosters | Bank files, ledger |

Stock levels pass from warehouse to ordering every 15 minutes. Confirmed orders pass to the warehouse every 10 minutes until cut-off. Proof of delivery passes from tablets to billing when a tablet has a connection. Tablets store up to two days of deliveries.

## 6. Roles and teams

| Team | People | Led by | Responsibilities |
|---|---|---|---|
| Executive | 5 | Managing director | Budget, contracts, company direction |
| Warehouse | 97 | Warehouse operations manager | Receiving, storage, picking, loading |
| Transport | 71 | Transport manager | Drivers, routing, linehaul, workshop |
| Quality and food safety | 9 | Quality manager | Temperature records, stock release, recalls, audits |
| Customer service | 16 | Customer service manager | Telephone orders, enquiries, delivery problems |
| Sales | 11 | Sales manager | Shop visits, new accounts, ranges, promotions |
| Purchasing | 10 | Purchasing manager | Suppliers, purchase orders, stock cover |
| Finance and payroll | 9 | Finance manager | Billing, receivables, payables, wages |
| Technology | 6 | Technology manager | Systems, network, devices, backup |
| People and safety | 2 | People manager | Recruitment, training, workplace safety |

The control desk is part of transport. It is staffed by one controller per shift during Corrabel operating hours. On-call rosters exist for technology, quality, refrigeration and transport. The on-call person answers within 15 minutes.

The operations manager for the shift is the incident lead until relieved. The incident lead for a systems outage is the technology manager. The incident lead for a food safety matter is the quality manager.

Spending authority: shift managers to $5,000, team managers to $25,000, finance manager to $100,000, managing director above that amount.

## 7. Restoration order

After an outage affecting several systems, services are restored in this order:

1. Power and refrigeration.
2. Network and sign-in.
3. Temperature monitoring.
4. Warehouse.
5. Customer accounts.
6. Ordering.
7. Routing.
8. Supplier portal.
9. Billing.
10. Payroll. This moves to position 5 from Tuesday 12:00 to Thursday 12:00.
11. Email, file storage and reporting.

| System | Target time to restore | Maximum data loss |
|---|---|---|
| Temperature monitoring | 1 hour | 5 minutes |
| Warehouse | 4 hours | 15 minutes |
| Customer accounts | 6 hours | 1 hour |
| Ordering | 6 hours | 15 minutes |
| Routing | 8 hours | 1 hour |
| Supplier portal | 24 hours | 4 hours |
| Billing | 48 hours | 4 hours |
| Payroll | 48 hours | 24 hours |

Backups run every 15 minutes for warehouse, hourly for customer accounts, every four hours for billing, and nightly for file storage. A restore test is run each quarter. Each system has a named owner who confirms that it works before general use resumes.

## 8. Normal procedures

**Receiving.** Suppliers book a dock time. Receivers check product, quantity, batch, use-by date and temperature. Accepted stock is scanned and put away within 30 minutes. Rejected stock is returned on the same vehicle.

**Storage.** Chilled rooms run at 1 to 4 degrees. Freezers run at minus 18 degrees or colder. Stock is rotated by earliest use-by date.

**Ordering and picking.** Orders close at 15:00. Picking runs from 16:00 to 01:00, with depot orders finished by 21:30. Ambient lines are picked first, then chilled, then frozen.

**Despatch.** Trucks are pre-cooled for 45 minutes. The loader records product temperature for each zone. Linehaul leaves Corrabel at 22:00. Delivery trucks leave from 03:00.

**Delivery.** The driver records arrival time, product temperature and a signature or photograph. Shortages and damage are entered on the tablet at the shop.

**Temperature alarms.** An alarm is raised when chilled air exceeds 5 degrees for 20 minutes or frozen air exceeds minus 15 degrees for 20 minutes. The controller acknowledges the alarm and contacts the on-call quality officer. Affected stock is placed on hold in the warehouse system until quality records a decision.

**Manual operation.** Each site holds printed pick forms, delivery dockets, temperature sheets and a contact list. The contact list and standing orders are printed daily at 15:30. Manual records are entered when systems return.

**Credits.** Shops report problems within 24 hours of delivery. Customer service records the claim. Finance posts approved credits within five working days.

**System changes.** Changes are requested, tested and approved by the system owner. The change window is Saturday 15:00 to Sunday 12:00.

**Recalls.** Quality identifies affected batches from warehouse records, places stock on hold and contacts the shops supplied.

## 9. Service levels

| Measure | Target |
|---|---|
| Deliveries within the agreed two-hour window | 95 per cent |
| Cartons supplied against cartons ordered | 97.5 per cent |
| Picking accuracy | 99.6 per cent |
| Deliveries within temperature limits | 100 per cent |
| Telephone calls answered within 60 seconds | 85 per cent |
| Delivery problems answered | Within 2 working hours |
| Ordering system availability | 99.5 per cent per month |
| Affected shops contacted in a recall | Within 4 hours |

Shops receive between one and five deliveries per week. Urgent van deliveries are available within 120 km of Corrabel or Tarrigan Creek, subject to vehicle availability.
