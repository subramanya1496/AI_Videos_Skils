S=[
("b01","Config and storage","Your app needs settings, passwords, and a place to keep its data. In this video, you will learn config maps, secrets, volumes, persistent volume claims, and storage classes. Everything a real app needs, beyond just running."),
("b02","Kubernetes series, video 3","This is video three of the Kubernetes series on Simple Stacks. Video one covered the basics, and video two covered deployments and services. If those are new, watch them first. Next video, we cover Jenkins C I C D."),
("b03","What we will cover","Our plan. Config maps, for settings. Secrets, for sensitive values. Volumes, for sharing files. Then persistent volumes and claims, storage classes, and stateful sets. Finally, a demo, three scenarios, and a quiz."),
("b04","Why separate config","Never bake settings into your image. Different environments need different values, like a database address, or a log level. Keep the image identical everywhere, and inject the configuration from outside. Same image, many environments."),
("b05","What is a ConfigMap","A config map stores non secret settings, as key value pairs. Or even whole files. It lives in the cluster, separate from your pods. Change it, without rebuilding your image. Keep passwords out of it."),
("b06","ConfigMap YAML","Here is a config map. Kind config map. Under data, log level equals info, and app mode equals production. Just plain keys and values. Apply it with kubectl apply, like any other object."),
("b07","Create from the CLI","You can also create one from the command line. Kubectl create config map, app config, dash dash from literal, log level equals info. Or dash dash from file, to load a whole file, like nginx dot conf."),
("b08","As environment variables","Use it as environment variables. In the container, add env from, config map ref, app config. Every key becomes a variable. Or use value from, config map key ref, to pick a single key, and rename it."),
("b09","As mounted files","Or mount it as files. Add a volume of type config map, and mount it at a path. Each key becomes a file, and the value is the file content. Great for config files, that your app reads from disk."),
("b10","Env vs files","So which one? Environment variables are simple, but fixed when the pod starts. Mounted files are a little more work, but they can update while the pod runs. Choose based on whether your app can reload."),
("b11","Updating config","Here is a catch. Change the config map, and running pods using environment variables do not notice. Restart them, with kubectl rollout restart. Mounted files do update, after about a minute, but your app must re read them."),
("b12","Immutable ConfigMaps","For safety, set immutable true. Then the config map can never change. You create a new one instead. This protects against accidents, and reduces load on the cluster. A common trick is to put a version in the name."),
("b13","What is a Secret","A secret is like a config map, for sensitive data. Passwords, A P I keys, tokens, and certificates. Pods use it the same way, with environment variables, or mounted files. The difference is how Kubernetes handles it."),
("b14","Create a Secret","Kubectl create secret generic, db secret, dash dash from literal, password equals, and your value. Kubernetes stores it in the cluster. Kubectl get secret shows the type and number of keys, but not the values."),
("b15","Base64 is not encryption","Important warning. Secret values are only base sixty four encoded. That is not encryption. Anyone who can read the secret can decode it, with one command. Treat base sixty four as formatting, not protection."),
("b16","Protecting secrets","To really protect secrets, turn on encryption at rest in the cluster. Use R B A C, so only the right people and apps can read them. Never commit secret files to Git. Cloud secret managers, and sealed secrets, help."),
("b17","Using a Secret","Use a secret in a pod with value from, secret key ref. Name the secret, and the key. The app sees a normal environment variable. Or mount the secret as a volume, so files appear, in a read only, memory backed folder."),
("b18","Secret types","Secrets have types. Opaque is the default, for any data. Docker config json holds registry logins, used with image pull secrets, for private images. T L S holds a certificate and key, which ingress uses for https."),
("b19","Simple rule","So, a simple rule. Plain settings go in config maps. Anything sensitive goes in secrets. And never commit secret values to Git. A leaked repository is a leaked password."),
("b20","Containers forget","Files inside a container disappear when it restarts. A crashed container starts fresh, with a clean file system. So anything written inside is lost. If data matters, it must live in a volume."),
("b21","What is a volume","A volume is a folder that outlives the container. You declare it in the pod, then mount it into containers. Two parts. Volumes, under spec. And volume mounts, under each container. The names must match."),
("b22","Volume YAML","Here is the pattern. Under the container, volume mounts, name, shared, mount path, slash data. Under spec, volumes, name, shared, and the type, here empty dir. The matching name connects the two."),
("b23","emptyDir","Empty dir is the simplest volume. It starts empty when the pod starts, and is deleted when the pod is deleted. It survives container restarts, and containers in the same pod can share it. Perfect for scratch space, and caches."),
("b24","hostPath","Host path mounts a folder from the node itself. It helps system agents, and quick tests on minikube. But it is risky. Data is tied to one node, and it exposes the host. Avoid it for normal applications."),
("b25","Volume types summary","Quick summary. Empty dir, temporary, shared inside a pod. Config map and secret volumes, inject configuration. Host path, a node folder, avoid it. And persistent volume claims, for data that must survive. That is next."),
("b26","The storage problem","What if a pod is deleted, or moves to another node? An empty dir is gone. A database would lose everything. We need storage that lives outside the pod, and is managed separately. That is what persistent volumes are for."),
("b27","Persistent Volume","A persistent volume, or P V, is a piece of storage in the cluster. It could be a cloud disk, or a network share. It is a cluster resource, like a node. Admins create it, or it is created automatically."),
("b28","Persistent Volume Claim","A persistent volume claim, or P V C, is a request for storage. Your app says, I need ten gigabytes, with this access mode. Kubernetes finds a matching P V, and binds them together. Pods use claims, never volumes directly."),
("b29","The renting analogy","Think of renting. The persistent volume is the apartment. The claim is your rental request. And the pod is you, moving in. The pod only knows the claim, not the disk behind it. That keeps apps portable."),
("b30","PVC YAML","Here is a claim. Kind persistent volume claim. Access modes, read write once. Resources, requests, storage, one gigabyte. That is all. Apply it, and Kubernetes finds, or creates, a volume that fits."),
("b31","Use the claim in a pod","Then use it in a pod. Under volumes, add persistent volume claim, claim name, data pvc. Mount it at, slash var, slash lib, slash data. Delete the pod, and the data stays. A new pod can use the same claim."),
("b32","Access modes","Access modes say who may mount it. Read write once, one node, read and write. Read only many, many nodes, read only. Read write many, many nodes, read and write, which needs storage like N F S. Most disks only support read write once."),
("b33","Reclaim policy","What happens when you delete a claim? The reclaim policy decides. Delete removes the volume, and the data. Retain keeps the data, for manual cleanup. For important data, consider retain, to avoid sad surprises."),
("b34","Storage classes","Creating volumes by hand does not scale. A storage class describes a kind of storage, like fast S S D, or cheap disk. Name a class in your claim, and Kubernetes creates the volume automatically. This is called dynamic provisioning."),
("b35","Default storage class","Most clusters have a default storage class. On minikube, it is called standard. If your claim names no class, the default is used. Check with kubectl get storage class. On a cloud, it creates cloud disks for you."),
("b36","Pending claims","A claim can stay pending. Common reasons. No storage class exists, or there is no default. No volume matches the size or access mode. Or the storage system is not ready. Use kubectl describe P V C, and read the events."),
("b37","StatefulSets","Deployments treat pods as interchangeable. Databases are different. A stateful set gives each pod a stable name, like db zero, db one, and its own storage. Volume claim templates create one claim per pod. Pods keep their data, and identity."),
("b38","StatefulSet usage","Stateful sets start pods in order, and keep their names. They pair with a headless service, from last video, for stable network names. Use them for databases and queues. For ordinary web apps, a deployment is still best."),
("b39","Demo: config and secret","Demo. Create a config map, with log level debug. Create a secret, with a password. Apply a pod that uses both. Then kubectl exec, and print the environment. You can see both values. Output is illustrative."),
("b40","Demo: persistent data","Demo. Apply a claim for one gigabyte. Check kubectl get P V C, and the status is bound. Start a pod, and write a file into the mounted folder. Delete the pod, start another, and the file is still there."),
("b41","Demo: updating a ConfigMap","Demo. Edit the config map, and change the log level. After a minute, the mounted file shows the new value. The environment variable still shows the old one. Run kubectl rollout restart, and the new pods get the new value."),
("b42","Scenario: config not found","Scenario. A pod is stuck, in create container config error. Describe the pod, and the event says, config map not found. The name is wrong, or it is in another namespace. Config maps and secrets must be in the pod's namespace."),
("b43","Scenario: pending claim","Scenario. A claim stays pending forever. Describe it. The event says, no storage class found. Create a default storage class, or name an existing one in the claim. The claim then binds, within seconds."),
("b44","Scenario: lost data","Scenario. Your database lost its data after a restart. It was writing to the container file system, not to a mounted volume. Mount a persistent volume claim at the data folder. Now the data survives restarts."),
("b45","Common mistakes","Common mistakes. Passwords in config maps. Secret files committed to Git. Believing base sixty four is encryption. Using empty dir for important data. Forgetting that environment variables need a restart. And using host path in production."),
("b46","Quiz time","Quiz time. Question one. Why is a secret not truly secure by default? Question two. What is the difference between a P V and a P V C? Question three. A claim shows pending. Name two causes. Pause, and think."),
("b47","Quiz answers","Answers. One, values are only base sixty four encoded, so you need R B A C, and encryption at rest. Two, a P V is the storage, a P V C is the request for it. Three, no storage class, or no matching volume."),
("b48","Recap and subscribe","Let's recap. Config maps hold settings. Secrets hold sensitive values, with care. Volumes share files, and persistent volume claims keep data safe. Please like, and subscribe to Simple Stacks. Next, Jenkins C I C D for beginners."),
]
CTA="Want the full story, in detail? Watch my video, Kubernetes Config and Storage, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Config or secret?","Config map, or secret? Which one should you use?"),
("r1b","ConfigMap","A config map holds plain settings, like log level."),
("r1c","Secret","A secret holds passwords, and A P I keys."),
("r1d","Rule","Never put passwords in a config map."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Pod data vanishes","Pod storage is temporary."),
("r2b","The problem","Delete a pod, and its files are gone."),
("r2c","The fix","Create a persistent volume claim, and mount it in the pod."),
("r2d","Result","Delete the pod. The data stays."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Secrets not encrypted","Kubernetes secrets are not encrypted."),
("r3b","Base64","They are only base sixty four encoded."),
("r3c","Decode","Anyone with access can decode them in one command."),
("r3d","Protect","Use R B A C, and encryption at rest."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('b')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
import os
for k in "123":
    rr=[dict(o) for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    os.makedirs(f'../reels/r{k}',exist_ok=True)
    open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
