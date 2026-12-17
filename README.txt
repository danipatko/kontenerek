What is the role of a Deployment?
A deployment gyakorlatilag a célállapota az applikációnak. Ennek a segítségével deklaratívan lehet leírni az app kívánt állapotát. A Kubernetes ennek segítségével tudja progresszíven frissíteni a meglévő állapotát (podok és replicasetek), és tud rollbackelni, ha valami félremegy.

What is the role of a ReplicaSet?
Biztosítja, hogy egy adott számú pod fut egyidejűleg. Ha hiányzik egy pod, akkor csinál egyet, ha túl sok van akkor kilövi őket.

What is the role of a Service?
Egy service egy stabil network endpointot biztosít a külvilág számára, amivel el lehet érni podok egy csoportját. Egy service egy stabil DNS nevet és belső IP címet ad. Erre azért van szükség, mert a podok dinamikusan változhatnak (pl. replicaset hozzáad egy új podot), és ezek új belső IP címet kapnak, és enélkül nehéz lenne elérni őket.

Why does deleting a Pod not permanently break the application?
A pod kikerül a deployment/replicaset által megszabott állapotból. Ilyen esetben a replicaset automatikusan létrehoz egy új példányt, és másodperceken belül elérhető lesz. Mindeközben a service pedig olyan podoknak továbbítja a forgalmat, amelyek egészségesek és tudják fogadni a requesteket. Az nginx esetében ez utóbbi meghiúsult, mivel csak 1 replica volt, ezért kb. 2 másodpercre elérhetetlen volt a szolgáltatás.

What happens to the HPA replica count when a Python Pod is deleted?
Semmi. A replica count azt határozza meg, hogy mennyi podot szeretnénk futtatni. A deployment igyekszik a valós futó példányok számát ehhez az értékhez igazítani. De pl. a HPA ezt meg tudja változtatni, upscaling esetén.

