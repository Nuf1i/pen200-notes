# Module 22.1 · Active Directory - introduction (portal capture)

> وثيقة مرجعية للوكلاء فقط (agent-facing). النص أدناه نسخة حرفية من البوابة الرسمية لغرض المراجعة؛ لا يُنسخ إلى الموقع. نص الموقع بصياغة مستقلة، والأوامر من `nufe.app`.

الموقع المنشور: [#m22](https://nuf1i.github.io/pen200-notes/#m22) · [#m22-g1](https://nuf1i.github.io/pen200-notes/#m22-g1)

---

```text
PEN-200 Module 22. Active Directory Introduction and Enumeration
URL: https://portal.offsec.com/courses/pen-200-44065/learning/active-directory-introduction-and-enumeration-45847/active-directory---introduction-46016
Captured section: 22.1. Active Directory - introduction (verbatim)
(Module landing text before it, verbatim:)
In this Learning Module, we will cover the following Learning Units:
Introduction to Active Directory
Active Directory enumeration using manual tools
Enumerating Active Directory using automated tools

Active Directory Domain Services, often referred to as Active Directory (AD), is a service that allows system administrators to update and manage operating systems, applications, users, and data access on a large scale. Active Directory is installed with a standard configuration; however, system administrators often customize it to fit the needs of the organization.

From a penetration tester's perspective, Active Directory is very interesting as it typically contains a wealth of information. If we successfully compromise certain objects within the domain, we may be able to take full control over the organization's infrastructure.

In this Learning Module, we will focus on the enumeration aspect of Active Directory. The information we will gather throughout the Module will have a direct impact on the various attacks we will do in the upcoming Attacking Active Directory Authentication and Lateral Movement in Active Directory Modules.

==== 22.1. Active Directory - introduction ====

This Learning Unit will cover the following Learning Objectives:
Introduction to Active Directory
Define our enumeration goals

While Active Directory itself is a service, it also acts as a management layer. AD contains critical information about the environment, storing information about users, groups, and computers, each referred to as objects. Permissions set on each object dictate the privileges that object has within the domain

Configuring and maintaining an instance of Active Directory can be daunting for administrators, especially since the wealth of contained information often creates a large attack surface.

The first step in configuring an instance of AD is to create a domain name such as corp.com in which corp is often the name of the organization itself. Within this domain, administrators can add various types of objects that are associated with the organization such as computers, users, and group objects.

An AD environment has a critical dependency on the Domain Name System (DNS) service. As such, a typical domain controller will also host a DNS server that is authoritative for a given domain.

To ease the management of various objects and assist with management, system administrators often organize these objects into Organizational Units (OUs).

OUs are comparable to file system folders in that they are containers used to store objects within the domain. Computer objects represent actual servers and workstations that are domain-joined (part of the domain), and user objects represent accounts that can be used to log in to the domain-joined computers. In addition, all AD objects contain attributes, which will vary depending on the type of object. For example, a user object may include attributes such as first name, last name, username, phone number, etc.

AD relies on several components and communication services. For example, when a user attempts to log in to the domain, a request is sent to a Domain Controller (DC), which checks whether or not the user is allowed to log in to the domain. One or more DCs act as the hub and core of the domain, storing all OUs, objects, and their attributes. Since the DC is such a central domain component, we'll pay close attention to it as we enumerate AD.

Objects can be assigned to AD groups so that administrators can manage those objects as a single unit. For example, users in a group could be given access to a file server share or given administrative access to various clients in the domain. Attackers often target high-privileged groups.

Members of Domain Admins are among the most privileged objects in the domain. If an attacker compromises a member of this group (often referred to as domain administrators), they essentially gain complete control over the domain.

This attack vector could extend beyond a single domain since an AD instance can host more than one domain in a domain tree or multiple domain trees in a domain forest. While there is a Domain Admins group for each domain in the forest, members of the Enterprise Admins group are granted full control over all the domains in the forest and have Administrator privilege on all DCs. This is obviously a high-value target for an attacker.

We will leverage these and other concepts in this Module as we focus on the extremely important aspect of AD enumeration. This important discipline can improve our success during the attack phase. We will leverage a variety of tools to manually enumerate AD, most of which rely on the Lightweight Directory Access Protocol (LDAP). Once we've introduced foundational techniques, we will leverage automation to perform enumeration at scale.

(No callouts, commands, lab IPs/creds or figures in this section.)
```
