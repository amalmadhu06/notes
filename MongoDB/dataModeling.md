## Data Modelling in MongoDB

MongoDB supports two types of data modelling. They are <br> 
#### 1. Embedded Data Model
In Embedded Data Model, we can embed related data in same document. It is also known as denormalized data model.
Example : 
```json
{
	_id: ,
	Emp_ID: "10025AE336"
	Personal_details:{
		First_Name: "Radhika",
		Last_Name: "Sharma",
		Date_Of_Birth: "1995-09-26"
	},
	Contact: {
		e-mail: "radhika_sharma.123@gmail.com",
		phone: "9848022338"
	},
	Address: {
		city: "Hyderabad",
		Area: "Madapur",
		State: "Telangana"
	}
}
```

#### 2. Normalized Data Model
In normalized data model, we can refer the sub documents in the original document, using references. We can rewrite the above into four different documents like : 
* Employee
```json
{
	_id: <ObjectId101>,
	Emp_ID: "10025AE336"
}
```
* Personal_details
```json
{
  _id: <ObjectId102>,
  empDocID: " ObjectId101",
  First_Name: "Radhika",
  Last_Name: "Sharma",
  Date_Of_Birth: "1995-09-26"

}
```
* Contact
```json
{
	_id: <ObjectId103>,
	empDocID: " ObjectId101",
	e-mail: "radhika_sharma.123@gmail.com",
	phone: "9848022338"
}
```
* Address
```json
{
	_id: <ObjectId104>,
	empDocID: " ObjectId101",
	city: "Hyderabad",
	Area: "Madapur",
	State: "Telangana"
}
```


### Things to consider while designing schema
1. Design your schema according to user requirements.
2. Combine objects into one document if you will use them together. Otherwise separate them (but make sure there should not be need of joins).
3. Duplicate the data (but limited) because disk space is cheap as compare to compute time.
4. Do joins while write, not on read.
5. Optimize your schema for most frequent use cases.
6. Do complex aggregation in the schema.